# iOS App 设计 Skill

这是一个面向 Codex 的研究型 iOS 产品设计 Skill。它包含 20 套可区分的视觉系统、
真实渲染后的 OKLCH 取色测量、迭代留档，以及产品、风格、颜色三套独立评分。

![软金融案例](docs/assets/fintech-after.png)

## 它解决什么问题

AI 生成的 App 很容易退化成“白底卡片加一个强调色”。这个 Skill 会强制：

- 先定义产品循环、内容数据和交互状态，再开始视觉设计；
- 从 20 套风格中选择与产品机制匹配的一套；
- 把设计研究转化为原创机制，而不是复制作品构图；
- 用具体 HEX、面积比例、明度/色度阶梯和相邻关系定义颜色；
- 生成后重新取色，检查最终像素是否符合颜色合同；
- 每轮保留设计稿、提示词、Skill 快照和评分，失败轮次也不覆盖；
- 分别验证产品质量、风格辨识度和颜色完成度。

## 安装

```bash
git clone https://github.com/xipi-111/design-ios-apps-skill.git \
  ~/.codex/skills/design-ios-apps
```

在 Codex 中可以这样使用：

```text
使用 $design-ios-apps 设计一款中文 iPhone 记账应用。
选择合适的风格，每轮留档，并给设计评分。
```

## 颜色测量

macOS 上可以直接运行：

```bash
swift scripts/extract_palette.swift /你的/设计归档目录 8 palette.json
```

它会输出主色 HEX、OKLCH、面积占比、最大色块、加权色度和明度跨度。

## 验证标准

一套风格必须同时达到：

- 产品设计不低于 85/100；
- 风格辨识度不低于 8/10；
- 实测颜色完成度不低于 8/10；
- 没有硬性失败项；
- 所有设计合同、取色数据、评分和迭代记录完整。

目前 20 套风格全部通过。完整的前后变化和失败轮次见
[验证报告](docs/validation.md)。

## 开源协议

[MIT](LICENSE)
