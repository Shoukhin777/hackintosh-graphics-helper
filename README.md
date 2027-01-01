# Hackintosh Graphics Helper

Intel graphics in a Hackintosh: pick the right ig-platform-id, turn the bytes the right way round, and check the graphics entries of an OpenCore config.

**Created and owned by Shoukhin.** Python 3.10 or later, standard library only. Part of the [Hackintosh Guide](https://github.com/Shoukhin777/hackintosh-guide).

The ID of an Intel graphics layout is written one way in guides (`0x3E9B0007`) and stored the other way round in the config (`07009B3E`). Getting this wrong gives a black screen or a slow, stuttering desktop.

## What should I enter?

    $ python tool.py suggest coffee-lake desktop --small-memory

    3E9B0007  in the config: 07009B3E  (BwCbPg== in a text editor)
    Coffee Lake, desktop type, 3 display outputs, takes 58 MB

    If the screen stays black, try:
      3E9B0000  in the config: 00009B3E  (AACbPg== in a text editor)

    Put this into DeviceProperties > Add:

    <key>PciRoot(0x0)/Pci(0x2,0x0)</key>
    <dict>
    	<key>AAPL,ig-platform-id</key>
    	<data>
    	BwCbPg==
    	</data>
    	<key>framebuffer-patch-enable</key>
    	<data>
    	AQAAAA==
    	</data>
    	<key>framebuffer-stolenmem</key>
    	<data>
    	AAAwAQ==
    	</data>
    </dict>

- `--no-screen`: the screen hangs on an AMD card, and the Intel chip only helps with video.
- `--small-memory`: the BIOS gives the chip less than 64 MB and has no setting for it.

Generations: sandy-bridge, ivy-bridge, haswell, broadwell, skylake, kaby-lake, coffee-lake, comet-lake, ice-lake. Each as desktop or laptop where it exists.

## Turn one number

    $ python tool.py swap 0x3EA50009

    3EA50009  in the config: 0900A53E  (CQClPg== in a text editor)
    Coffee Lake, mobile type, 3 display outputs, takes 58 MB.

## Is my config right?

    $ python tool.py check example.plist

    wrong  AAPL,ig-platform-id 3E9B0007 is 07009B3E: Coffee Lake layout with the bytes the wrong way round. Enter 07009B3E instead.
    wrong  framebuffer-stolenmem has no effect without framebuffer-patch-enable = 01000000.

It finds turned bytes, unknown layouts, entries in the wrong place, and patches that lack their switch. The exit code is 1 if something is wrong.

## Where the facts are from

The 145 layouts in [layouts.py](layouts.py) come from the tables in WhateverGreen's Intel graphics manual. The suggestions follow that manual and the OpenCore Install Guide, both read on 1 January 2027.

## Limits

For Intel graphics from Sandy Bridge to Ice Lake. Later Intel graphics have no macOS driver. It suggests where to start; some laptops need further patches for their outputs.

Apple allows macOS only on its own computers. Read the [notes about the license](https://github.com/Shoukhin777/hackintosh-guide/blob/main/docs/01-before-you-start.md#is-it-allowed) first.

## Tests

    python -m unittest -v

The tests run on Linux and Windows with Python 3.10 and 3.13.

## License

MIT. Apple, Mac and macOS are trademarks of Apple Inc. This project has nothing to do with Apple.
