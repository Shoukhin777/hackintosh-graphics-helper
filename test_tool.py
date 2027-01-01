import contextlib, io, plistlib, tempfile, unittest
from pathlib import Path
import graphics as G
import tool
from layouts import LAYOUTS


def config(**props):
    return {'DeviceProperties': {'Add': {G.IGPU: {k.replace('_', '-').replace('AAPL-', 'AAPL,'): v for k, v in props.items()}}}}


def run(*a):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = tool.main(list(a))
    return code, out.getvalue()


class Bytes(unittest.TestCase):
    def test_known_pairs(self):
        # the same pairs are printed in the official guides
        for written, in_config in (('0x3E9B0007', '07009B3E'), ('0x0166000A', '0A006601'), ('0D220003', '0300220D'), ('0x59120003', '03001259'), ('0x3EA50009', '0900A53E'), ('0x8A520000', '0000528A'), ('3E9B', '9B3E0000')):
            self.assertEqual(G.stored(G.number(written)).hex().upper(), in_config)

    def test_bad_numbers(self):
        for t in ('', 'xyz', '123456789', '0x'):
            with self.assertRaises(G.Problem):
                G.number(t)

    def test_memory_patch_is_19_mb(self):
        self.assertEqual(G.block(0x3E9B0007, fix_memory=True)[G.IGPU]['framebuffer-stolenmem'].hex().upper(), '00003001')


class Layouts(unittest.TestCase):
    def test_every_choice_is_a_real_layout(self):
        for (family, kind), (first, others, offline, device, note) in G.CHOICES.items():
            for n in [first, *others]:
                self.assertIsNotNone(G.find(n), f'{n:08X}')
                self.assertGreater(G.find(n)[2], 0)
            if offline:
                self.assertEqual(G.find(offline)[2], 0, f'{offline:08X}')

    def test_no_layout_reads_as_another_when_turned(self):
        everything = {n for rows in LAYOUTS.values() for n in rows}
        for n in everything:
            self.assertNotIn(int.from_bytes(G.stored(n), 'big'), everything)

    def test_snippet_is_a_valid_part(self):
        block = G.block(0x3EA50009, 0x3E9B, True)
        text = f'<plist version="1.0"><dict>{G.snippet(block)}</dict></plist>'
        self.assertEqual(plistlib.loads(text.encode()), block)

    def test_sandy_bridge_key(self):
        self.assertIn('AAPL,snb-platform-id', G.block(0x00030010)[G.IGPU])


class Check(unittest.TestCase):
    def levels(self, c):
        return [x for x, _ in G.review(c)]

    def test_good(self):
        self.assertEqual(self.levels(config(AAPL_ig_platform_id=bytes.fromhex('07009B3E'), framebuffer_patch_enable=G.stored(1), framebuffer_stolenmem=bytes.fromhex('00003001'))), ['ok'])

    def test_turned_bytes(self):
        rows = G.review(config(AAPL_ig_platform_id=bytes.fromhex('3E9B0007')))
        self.assertEqual(rows[0][0], 'wrong')
        self.assertIn('Enter 07009B3E instead', rows[0][1])

    def test_turned_device_id(self):
        self.assertEqual(self.levels(config(AAPL_ig_platform_id=bytes.fromhex('0900A53E'), device_id=bytes.fromhex('00003E9B'))), ['ok', 'wrong'])

    def test_patch_without_switch(self):
        self.assertIn('wrong', self.levels(config(AAPL_ig_platform_id=bytes.fromhex('07009B3E'), framebuffer_con1_type=bytes.fromhex('00080000'), framebuffer_patch_enable=G.stored(1))))

    def test_wrong_place_and_type(self):
        c = {'DeviceProperties': {'Add': {'PciRoot(0x0)/Pci(0x1F,0x3)': {'AAPL,ig-platform-id': '07009B3E'}}}}
        self.assertEqual(self.levels(c), ['wrong', 'wrong'])

    def test_nothing_set(self):
        self.assertEqual(self.levels({'DeviceProperties': {'Add': {}}}), ['note'])


class Commands(unittest.TestCase):
    def test_suggest(self):
        for family, kind in G.CHOICES:
            code, text = run('suggest', family, kind)
            self.assertEqual(code, 0)
            self.assertIn('<data>', text)
        self.assertIn('0300C89B', run('suggest', 'comet-lake', 'desktop', '--no-screen')[1])

    def test_swap_and_check(self):
        self.assertEqual(run('swap', '0x3E9B0007')[0], 0)
        self.assertEqual(run('swap', '07009B3E')[0], 1)
        self.assertEqual(run('check', 'example.plist')[0], 1)

    def test_errors(self):
        with tempfile.TemporaryDirectory() as t:
            bad = Path(t, 'a.plist')
            bad.write_text('not a plist')
            for a in (['check', str(bad)], ['check', str(Path(t, 'none'))], ['swap', 'zz'], ['suggest', 'ice-lake', 'desktop'], ['suggest', 'ice-lake', 'laptop', '--no-screen']):
                with self.assertRaises(SystemExit) as e:
                    tool.main(a)
                self.assertNotEqual(e.exception.code, 0)


if __name__ == '__main__':
    unittest.main()
