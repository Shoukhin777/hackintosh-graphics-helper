#!/usr/bin/env python3
"""Intel graphics in a Hackintosh: pick the layout, get the byte order right, check a config."""
import argparse
import base64
import plistlib
import sys
import graphics as G


def show(n):
    return f'{n:08X}  in the config: {G.stored(n).hex().upper()}  ({base64.b64encode(G.stored(n)).decode()} in a text editor)'


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__)
    sub = a.add_subparsers(dest='do', required=True)
    families = sorted({f for f, _ in G.CHOICES})
    x = sub.add_parser('suggest', help='settings to start with for a processor generation')
    x.add_argument('family', choices=families)
    x.add_argument('kind', choices=('desktop', 'laptop'))
    x.add_argument('--no-screen', action='store_true', help='the screen hangs on a graphics card, the Intel chip only helps')
    x.add_argument('--small-memory', action='store_true', help='the BIOS gives the graphics chip less than 64 MB and has no setting for it')
    x = sub.add_parser('swap', help='turn an ID into the bytes for the config')
    x.add_argument('id', help='as it is written in guides, for example 0x3E9B0007 or 3E9B')
    x = sub.add_parser('check', help='check the graphics entries of a config.plist')
    x.add_argument('config')
    o = a.parse_args(argv)
    try:
        if o.do == 'swap':
            n = G.number(o.id)
            print(show(n))
            if n > 0xFFFF:
                text, turned = G.explain(n)
                print(text[0].upper() + text[1:] + '.')
                return 1 if turned else 0
            return 0
        if o.do == 'suggest':
            first, others, offline, device, note = G.choose(o.family, o.kind, o.no_screen)
            layout = offline if o.no_screen else first
            print(show(layout) + '\n' + G.explain(layout)[0])
            if others and not o.no_screen:
                print('\nIf the screen stays black, try:\n' + '\n'.join('  ' + show(n) for n in others))
            if note:
                print('\n' + note)
            print('\nPut this into DeviceProperties > Add:\n\n' + G.snippet(G.block(layout, None if o.no_screen else device, o.small_memory and not o.no_screen, o.family)))
            return 0
        with open(o.config, 'rb') as f:
            rows = G.review(plistlib.load(f))
        for level, text in rows:
            print(f'{level:6} {text}')
        return 1 if any(level == 'wrong' for level, _ in rows) else 0
    except G.Problem as e:
        sys.exit(f'Error: {e}')
    except OSError as e:
        sys.exit(f'Cannot read {o.config}: {e.strerror}')
    except Exception as e:
        if o.do == 'check':
            sys.exit(f'{o.config} is not a readable plist file: {e}')
        raise


if __name__ == '__main__':
    sys.exit(main())
