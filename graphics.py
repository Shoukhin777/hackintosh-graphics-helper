"""Intel graphics settings for OpenCore: byte order, the right layout, and the DeviceProperties block."""
import plistlib
import re
from layouts import LAYOUTS

IGPU = 'PciRoot(0x0)/Pci(0x2,0x0)'
# what to start with: layout that drives a screen, others to try, layout without outputs, device ID to add, note
CHOICES = {
    ('sandy-bridge', 'desktop'): (0x00030010, [], 0x00050000, None, 'macOS 10.13 is the last with this driver. The key is AAPL,snb-platform-id.'),
    ('sandy-bridge', 'laptop'): (0x00010000, [], None, None, 'macOS 10.13 is the last with this driver. The key is AAPL,snb-platform-id.'),
    ('ivy-bridge', 'desktop'): (0x0166000A, [0x01620005], 0x01620007, None, 'macOS 11 is the last with this driver.'),
    ('ivy-bridge', 'laptop'): (0x01660003, [0x01660004, 0x01660009], None, None, '01660003 is for 1366x768 screens, 01660004 for 1600x900 and more, 01660009 for some eDP screens. macOS 11 is the last with this driver.'),
    ('haswell', 'desktop'): (0x0D220003, [], 0x04120004, None, 'An HD 4400 needs the device ID 0412. macOS 12 is the last with this driver.'),
    ('haswell', 'laptop'): (0x0A260006, [0x0A260005], None, 0x0412, 'The device ID is needed for HD 4200, 4400 and 4600. macOS 12 is the last with this driver.'),
    ('broadwell', 'desktop'): (0x16220007, [], None, None, 'macOS 12 is the last with this driver.'),
    ('broadwell', 'laptop'): (0x16260006, [], None, None, 'An HD 5600 needs the device ID 1626. macOS 12 is the last with this driver.'),
    ('skylake', 'desktop'): (0x19120000, [], 0x19120001, None, 'For macOS 13 to 15, use the Kaby Lake values and the device ID 5912.'),
    ('skylake', 'laptop'): (0x19160000, [0x191E0000, 0x191B0000], None, None, 'For macOS 13 to 15, use the Kaby Lake values and the device ID 5916 or 591B.'),
    ('kaby-lake', 'desktop'): (0x59120000, [], 0x59120003, None, 'macOS 26 is not confirmed for this generation.'),
    ('kaby-lake', 'laptop'): (0x591B0000, [0x59160000], None, None, '591B0000 is for HD 615 to 650, 59160000 for UHD 620, which also needs the device ID 5916. macOS 26 is not confirmed for this generation.'),
    ('coffee-lake', 'desktop'): (0x3E9B0007, [0x3E9B0000], 0x3E910003, None, ''),
    ('coffee-lake', 'laptop'): (0x3EA50009, [0x3E9B0009, 0x3E9B0000], None, None, 'A UHD 620 (Whiskey Lake) also needs the device ID 3E9B or 3EA5.'),
    ('comet-lake', 'desktop'): (0x3E9B0007, [0x3E9B0000], 0x9BC80003, None, ''),
    ('comet-lake', 'laptop'): (0x3EA50009, [0x3E9B0009, 0x3E9B0000], None, 0x3E9B, ''),
    ('ice-lake', 'laptop'): (0x8A520000, [], None, None, ''),
}


class Problem(ValueError):
    pass


def number(text):
    """Reads 0x3E9B0007, 3E9B0007, 3E9B or 0x3E9B as they are written, highest digit first."""
    t = re.sub(r'^0x', '', text.strip(), flags=re.I)
    if not re.fullmatch(r'[0-9A-Fa-f]{1,8}', t):
        raise Problem(f'"{text}" is not a hexadecimal number with up to 8 digits')
    return int(t, 16)


def stored(n):
    """The four bytes as they are stored in the config: lowest byte first."""
    return n.to_bytes(4, 'little')


def find(n):
    """(family, type, outputs, memory) or None."""
    for family, rows in LAYOUTS.items():
        if n in rows:
            return (family, *rows[n])
    return None


def explain(n):
    """One line about a platform ID, and whether the bytes look turned around."""
    hit = find(n)
    if hit:
        mem = f', takes {hit[3]} MB' if hit[3] is not None else ''
        return f'{hit[0]}, {hit[1]} type, {hit[2]} display outputs{mem}', False
    turned = int.from_bytes(stored(n), 'big')
    if find(turned):
        return f'{find(turned)[0]} layout with the bytes the wrong way round', True
    return 'not a layout that macOS knows', False


def block(layout, device=None, fix_memory=False, family=''):
    """The DeviceProperties entry for the graphics chip."""
    key = 'AAPL,snb-platform-id' if family == 'sandy-bridge' or (find(layout) or ' ')[0] == 'Sandy Bridge' else 'AAPL,ig-platform-id'
    d = {key: stored(layout)}
    if device is not None:
        if device > 0xFFFF:
            raise Problem('a device ID has four digits, such as 3E9B')
        d['device-id'] = stored(device)
    if fix_memory:
        d['framebuffer-patch-enable'] = stored(1)
        d['framebuffer-stolenmem'] = stored(19 * 1024 * 1024)
    return {IGPU: d}


def snippet(props):
    """Only the part that goes inside DeviceProperties > Add."""
    lines = plistlib.dumps(props, sort_keys=False).decode().splitlines()
    return '\n'.join(x[1:] if x.startswith('\t') else x for x in lines[4:-2])


def choose(family, kind, offline=False):
    row = CHOICES.get((family, kind))
    if row is None:
        raise Problem(f'no {kind} settings for {family}')
    if offline and row[2] is None:
        raise Problem(f'no layout without outputs is listed for {family} {kind}')
    return row


def review(config):
    """Checks the graphics entries of a config. Returns a list of (level, text)."""
    out, add = [], (config.get('DeviceProperties') or {}).get('Add')
    if not isinstance(add, dict):
        raise Problem('this file has no DeviceProperties > Add section')
    found = False
    for path, props in add.items():
        if not isinstance(props, dict):
            continue
        for key in ('AAPL,ig-platform-id', 'AAPL,snb-platform-id'):
            if key not in props:
                continue
            found, v = True, props[key]
            if path != IGPU:
                out.append(('wrong', f'{key} stands under {path}. Intel graphics are at {IGPU}.'))
            if not isinstance(v, bytes) or len(v) != 4:
                out.append(('wrong', f'{key} must be 4 bytes of type Data.'))
                continue
            n = int.from_bytes(v, 'little')
            text, turned = explain(n)
            out.append(('wrong' if turned or not find(n) else 'ok', f'{key} {v.hex().upper()} is {n:08X}: {text}.' + (f' Enter {n:08X} instead.' if turned else '')))
            hit = find(n)
            if hit and hit[2] == 0 and 'framebuffer-patch-enable' in props:
                out.append(('note', 'This layout has no outputs, so the framebuffer patches are not needed.'))
        d = props.get('device-id')
        if path == IGPU and d is not None:
            if not isinstance(d, bytes) or len(d) != 4:
                out.append(('wrong', 'device-id must be 4 bytes, such as 9B3E0000.'))
            elif d[2:] != b'\0\0':
                out.append(('wrong', f'device-id {d.hex().upper()} looks turned around. The chip number comes first, lowest byte first, then 0000: 3E9B is 9B3E0000.'))
            else:
                out.append(('ok', f'device-id {d.hex().upper()} is {int.from_bytes(d, "little"):04X}.'))
        patches = [k for k in props if re.match(r'framebuffer-(?!patch-enable)', k)]
        if patches and props.get('framebuffer-patch-enable') != stored(1):
            out.append(('wrong', f'{patches[0]} has no effect without framebuffer-patch-enable = 01000000.'))
        for k in patches:
            m = re.match(r'framebuffer-(con\d+)-(?!enable)', k)
            if m and f'framebuffer-{m[1]}-enable' not in props:
                out.append(('wrong', f'{k} has no effect without framebuffer-{m[1]}-enable = 01000000.'))
    if not found:
        out.append(('note', 'No platform ID is set. That is right only if the processor has no Intel graphics.'))
    return list(dict.fromkeys(out))
