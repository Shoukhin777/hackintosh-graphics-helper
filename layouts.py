"""Intel graphics layouts (platform IDs) built into the macOS drivers: family, type, display outputs, memory taken in MB (None: not published).

Facts from the tables in WhateverGreen's Intel HD Graphics manual, read on 1 January 2027.
"""
LAYOUTS = {
    'Sandy Bridge': {
        0x00010000: ('mobile', 4, None), 0x00020000: ('mobile', 1, None), 0x00030010: ('desktop', 3, None), 0x00030020: ('desktop', 3, None),
        0x00030030: ('desktop', 0, None), 0x00040000: ('mobile', 3, None), 0x00050000: ('desktop', 0, None),
    },
    'Ivy Bridge': {
        0x01660000: ('desktop', 4, 24), 0x01620006: ('desktop', 0, 0), 0x01620007: ('desktop', 0, 0), 0x01620005: ('desktop', 3, 16),
        0x01660001: ('mobile', 4, 24), 0x01660002: ('mobile', 1, 24), 0x01660008: ('mobile', 3, 16), 0x01660009: ('mobile', 3, 16),
        0x01660003: ('mobile', 4, 16), 0x01660004: ('mobile', 1, 16), 0x0166000A: ('desktop', 3, 16), 0x0166000B: ('desktop', 3, 16),
    },
    'Haswell': {
        0x0C060000: ('desktop', 3, 209), 0x0C160000: ('desktop', 3, 209), 0x0C260000: ('desktop', 3, 209), 0x04060000: ('desktop', 3, 209),
        0x04160000: ('desktop', 3, 209), 0x04260000: ('desktop', 3, 209), 0x0D260000: ('desktop', 3, 209), 0x0A160000: ('desktop', 3, 209),
        0x0A260000: ('desktop', 3, 209), 0x0A260005: ('mobile', 3, 52), 0x0A260006: ('mobile', 3, 52), 0x0A2E0008: ('mobile', 3, 99),
        0x0A16000C: ('mobile', 3, 99), 0x0D260007: ('mobile', 4, 99), 0x0D220003: ('desktop', 3, 52), 0x0A2E000A: ('desktop', 3, 52),
        0x0A26000A: ('desktop', 3, 52), 0x0A2E000D: ('desktop', 2, 131), 0x0A26000D: ('desktop', 2, 131), 0x04120004: ('desktop', 0, 1),
        0x0412000B: ('desktop', 0, 1), 0x0D260009: ('mobile', 1, 99), 0x0D26000E: ('mobile', 4, 131), 0x0D26000F: ('mobile', 1, 131),
    },
    'Broadwell': {
        0x16060000: ('desktop', 3, 32), 0x160E0000: ('desktop', 3, 32), 0x16160000: ('desktop', 3, 32), 0x161E0000: ('desktop', 3, 32),
        0x16260000: ('desktop', 3, 32), 0x162B0000: ('desktop', 3, 32), 0x16220000: ('desktop', 3, 32), 0x160E0001: ('mobile', 3, 60),
        0x161E0001: ('mobile', 3, 60), 0x16060002: ('mobile', 3, 56), 0x16160002: ('mobile', 3, 56), 0x16260002: ('mobile', 3, 56),
        0x16220002: ('mobile', 3, 56), 0x162B0002: ('mobile', 3, 56), 0x16120003: ('mobile', 4, 56), 0x162B0004: ('desktop', 3, 56),
        0x16260004: ('desktop', 3, 56), 0x16220007: ('desktop', 3, 77), 0x16260005: ('mobile', 3, 56), 0x16260006: ('mobile', 3, 56),
        0x162B0008: ('desktop', 2, 69), 0x16260008: ('desktop', 2, 69),
    },
    'Skylake': {
        0x191E0000: ('mobile', 3, 56), 0x19160000: ('mobile', 3, 56), 0x19260000: ('mobile', 3, 56), 0x19270000: ('mobile', 3, 56),
        0x191B0000: ('mobile', 3, 56), 0x193B0000: ('mobile', 3, 56), 0x19120000: ('mobile', 3, 56), 0x19020001: ('desktop', 0, 1),
        0x19170001: ('desktop', 0, 1), 0x19120001: ('desktop', 0, 1), 0x19320001: ('desktop', 0, 1), 0x19160002: ('mobile', 3, 58),
        0x19260002: ('mobile', 3, 58), 0x191E0003: ('mobile', 3, 41), 0x19260004: ('mobile', 3, 35), 0x19270004: ('mobile', 3, 58),
        0x193B0005: ('mobile', 4, 35), 0x191B0006: ('mobile', 1, 39), 0x19260007: ('mobile', 3, 35),
    },
    'Kaby Lake': {
        0x591E0000: ('mobile', 3, 35), 0x87C00000: ('mobile', 3, 35), 0x59160000: ('mobile', 3, 35), 0x59230000: ('desktop', 3, 39),
        0x59260000: ('desktop', 3, 39), 0x59270000: ('desktop', 3, 39), 0x59270009: ('mobile', 3, 39), 0x59160009: ('mobile', 3, 39),
        0x59120000: ('desktop', 3, 39), 0x591B0000: ('mobile', 3, 39), 0x591E0001: ('mobile', 3, 39), 0x59180002: ('mobile', 0, 1),
        0x59120003: ('mobile', 0, 1), 0x59260007: ('desktop', 3, 79), 0x59270004: ('mobile', 3, 58), 0x59260002: ('mobile', 3, 58),
        0x87C00005: ('mobile', 3, 58), 0x591C0005: ('mobile', 3, 58), 0x591B0006: ('mobile', 1, 39),
    },
    'Coffee Lake': {
        0x3EA50009: ('mobile', 3, 58), 0x3E920009: ('mobile', 3, 58), 0x3E9B0009: ('mobile', 3, 58), 0x3EA50000: ('mobile', 3, 58),
        0x3E920000: ('mobile', 3, 58), 0x3E000000: ('mobile', 3, 58), 0x3E9B0000: ('mobile', 3, 58), 0x3EA50004: ('mobile', 3, 58),
        0x3EA50005: ('mobile', 3, 58), 0x3EA60005: ('mobile', 3, 58), 0x3E9B0006: ('mobile', 1, 39), 0x3E9B0008: ('mobile', 1, 58),
        0x3E9B0007: ('desktop', 3, 58), 0x3E920003: ('desktop', 0, 1), 0x3E910003: ('desktop', 0, 1), 0x3E980003: ('desktop', 0, 1),
        0x9BC80003: ('desktop', 0, 1), 0x9BC50003: ('desktop', 0, 1), 0x9BC40003: ('desktop', 0, 1),
    },
    'Ice Lake': {
        0xFF050000: ('mobile', 3, None), 0x8A710000: ('mobile', 6, None), 0x8A700000: ('mobile', 6, None), 0x8A510000: ('mobile', 6, None),
        0x8A5C0000: ('mobile', 6, None), 0x8A5D0000: ('mobile', 6, None), 0x8A520000: ('mobile', 6, None), 0x8A530000: ('mobile', 6, None),
        0x8A5A0000: ('mobile', 6, None), 0x8A5B0000: ('mobile', 6, None), 0x8A710001: ('mobile', 5, None), 0x8A700001: ('mobile', 5, None),
        0x8A510001: ('mobile', 3, None), 0x8A5C0001: ('mobile', 3, None), 0x8A5D0001: ('mobile', 3, None), 0x8A520001: ('mobile', 5, None),
        0x8A530001: ('mobile', 5, None), 0x8A5A0001: ('mobile', 5, None), 0x8A5B0001: ('mobile', 5, None), 0x8A510002: ('mobile', 3, None),
        0x8A5C0002: ('mobile', 3, None), 0x8A520002: ('mobile', 5, None), 0x8A530002: ('mobile', 5, None),
    },
}
