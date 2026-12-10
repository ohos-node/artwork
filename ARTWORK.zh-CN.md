<div align="center">
<p><a href="ARTWORK.md">English</a> | 简体中文</p>
</div>

# ohos-node 视觉资产

本仓库目前收录 ohos-node 的组织 Logo 及其配套资产。

视觉设计：Node Wings——几何蜂鸟表达轻量与便捷，六边形身体节点呼应 Node.js，蓝绿渐变融合 OpenHarmony 与 Node.js 的配色，象征两个生态的连接与共生。

本仓库提供深色圆角、深色方形和透明底版本。每个版本均提供独立 SVG 与 32×32、400×400、456×456、512×512 PNG 导出。

![ohos-node Logo 样式与导出参考](preview/ohos-node-logo-reference.svg)

## 全部资产

| 背景 | SVG | 32×32 PNG | 400×400 PNG | 456×456 PNG | 512×512 PNG |
|---|---|---|---|---|---|
| 深色圆角 | [SVG](assets/svg/ohos-node-logo-rounded.svg) | [32px](assets/png/32/ohos-node-logo-rounded-32.png) | [400px](assets/png/400/ohos-node-logo-rounded-400.png) | [456px](assets/png/456/ohos-node-logo-rounded-456.png) | [512px](assets/png/512/ohos-node-logo-rounded-512.png) |
| 深色方形 | [SVG](assets/svg/ohos-node-logo-square.svg) | [32px](assets/png/32/ohos-node-logo-square-32.png) | [400px](assets/png/400/ohos-node-logo-square-400.png) | [456px](assets/png/456/ohos-node-logo-square-456.png) | [512px](assets/png/512/ohos-node-logo-square-512.png) |
| 透明底 | [SVG](assets/svg/ohos-node-logo-transparent.svg) | [32px](assets/png/32/ohos-node-logo-transparent-32.png) | [400px](assets/png/400/ohos-node-logo-transparent-400.png) | [456px](assets/png/456/ohos-node-logo-transparent-456.png) | [512px](assets/png/512/ohos-node-logo-transparent-512.png) |

透明版本包含 Alpha 通道；深色圆角版本四角透明；深色方形版本整个画布完全不透明。

## 命名规则

```text
SVG：ohos-node-logo-<背景>.svg
PNG：ohos-node-logo-<背景>-<尺寸>.png
```

背景名称：

- `logo-rounded`：深色圆角底板。
- `logo-square`：深色方形底板。
- `logo-transparent`：完全透明背景。

## 目录结构

```text
assets/
├── svg/                         # 3 个独立 SVG
└── png/
    ├── 32/                      # 3 个 32×32 PNG
    ├── 400/                     # 3 个 400×400 PNG
    ├── 456/                     # 3 个 456×456 PNG
    └── 512/                     # 3 个 512×512 PNG
preview/
├── ohos-node-logo-reference.svg
└── ohos-node-logo-reference.png
source/
├── README.md                    # 英文生成说明
├── README.zh-CN.md              # 中文生成说明
├── generate.py                  # 全部资产的生成脚本
└── LICENSE                      # 生成脚本的源码许可证
```

## 图形与导出规格

- SVG 画布：512×512。
- 圆角版本：512 画布上的圆角半径为 112；方形版本半径为 0。
- 主蓝：`#4F8CFF`；翼尖蓝：`#3478F6`；青色：`#27B8C4`；主绿：`#91E35B`；浅绿：`#B2F07B`；深色：`#0D1626`。
- PNG 尺寸：32×32、400×400、456×456、512×512。
- 透明版本无背景矩形，PNG 保留 Alpha 通道。
