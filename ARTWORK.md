<div align="center">
<p>English | <a href="ARTWORK.zh-CN.md">简体中文</a></p>
</div>

# ohos-node Artwork

This repository currently includes the ohos-node organization logo and its related artwork.

Visual design: Node Wings — a geometric hummingbird representing lightness and convenience, a hexagonal body node referencing Node.js, and a blue-green gradient blending the color identities of OpenHarmony and Node.js to symbolize the connection and coexistence of the two ecosystems.

This repository provides dark rounded, dark square, and transparent variants. Each variant is available as a standalone SVG and as 32×32, 400×400, 456×456, and 512×512 PNG exports.

![ohos-node logo variants and export reference](preview/ohos-node-logo-reference.svg)

## Artwork Files

| Background | SVG | 32×32 PNG | 400×400 PNG | 456×456 PNG | 512×512 PNG |
|---|---|---|---|---|---|
| Dark rounded | [SVG](assets/svg/ohos-node-logo-rounded.svg) | [32px](assets/png/32/ohos-node-logo-rounded-32.png) | [400px](assets/png/400/ohos-node-logo-rounded-400.png) | [456px](assets/png/456/ohos-node-logo-rounded-456.png) | [512px](assets/png/512/ohos-node-logo-rounded-512.png) |
| Dark square | [SVG](assets/svg/ohos-node-logo-square.svg) | [32px](assets/png/32/ohos-node-logo-square-32.png) | [400px](assets/png/400/ohos-node-logo-square-400.png) | [456px](assets/png/456/ohos-node-logo-square-456.png) | [512px](assets/png/512/ohos-node-logo-square-512.png) |
| Transparent | [SVG](assets/svg/ohos-node-logo-transparent.svg) | [32px](assets/png/32/ohos-node-logo-transparent-32.png) | [400px](assets/png/400/ohos-node-logo-transparent-400.png) | [456px](assets/png/456/ohos-node-logo-transparent-456.png) | [512px](assets/png/512/ohos-node-logo-transparent-512.png) |

Transparent variants include an alpha channel. Rounded variants have transparent corners. Square variants are fully opaque across the entire canvas.

## Naming

```text
SVG: ohos-node-logo-<background>.svg
PNG: ohos-node-logo-<background>-<size>.png
```

Background names:

- `logo-rounded`: dark rounded tile.
- `logo-square`: dark square tile.
- `logo-transparent`: fully transparent background.

## Directory Structure

```text
assets/
├── svg/                         # 3 standalone SVG files
└── png/
    ├── 32/                      # 3 PNG files at 32×32
    ├── 400/                     # 3 PNG files at 400×400
    ├── 456/                     # 3 PNG files at 456×456
    └── 512/                     # 3 PNG files at 512×512
preview/
├── ohos-node-logo-reference.svg
└── ohos-node-logo-reference.png
source/
├── README.md                    # English generation guide
├── README.zh-CN.md              # Chinese generation guide
├── generate.py                  # Artwork generator
└── LICENSE                      # Generator source-code license
```

## Artwork and Export Specifications

- SVG canvas: 512×512.
- Rounded variants: 112px corner radius on the 512px canvas; square variants: 0.
- Primary blue: `#4F8CFF`; wingtip blue: `#3478F6`; cyan: `#27B8C4`; primary green: `#91E35B`; light green: `#B2F07B`; dark: `#0D1626`.
- PNG sizes: 32×32, 400×400, 456×456, and 512×512.
- Transparent variants have no background rectangle, and their PNG files retain an alpha channel.
