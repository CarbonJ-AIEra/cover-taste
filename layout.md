# 排版配置

标题确认后准备一份 JSON。三个画幅可以共用时间点，`crop` 以原帧左、上、右、下的像素表示。标题位置、字号和渐变以输出像素表示。

```json
{
  "accent_sample": [15, 240, 95, 750],
  "shade": [32, 29, 74],
  "layouts": {
    "3x4": {
      "time": 9.685,
      "crop": [82, 0, 1894, 2160],
      "fade": [322, 552],
      "lines": [
        {"y": 98, "size": 98, "weight": "bold", "parts": ["Claude 官方 ", {"accent": "FDE"}]},
        {"y": 218, "size": 138, "parts": ["课程学习指南"]}
      ]
    }
  }
}
```

`accent_sample` 读取第一个画幅的原帧，可在单个画幅里覆写。省略它可用 RGB 数组 `accent` 或默认白色。脚本会把取样色调成适合深色渐变的浅色。可用 `shade` 调整顶部底色。

原片等比缩放到画布宽度并贴底。若裁切框比目标画幅略宽，顶部不足的高度由渐变底色衔接，渐变须覆盖拼接线。若原片裁切框更窄，扩大取景或缩短裁切高度，让脚本保留画面底部。选帧后根据实际内容调整裁切框并看成图。

```bash
python3 scripts/render.py VIDEO LAYOUT.json --out-dir OUTPUT_DIRECTORY
```

配置文件中的 `layouts` 可包含 `4x3`、`3x4`、`16x9`，每个条目可独立设置时间、取景、渐变和文字。使用已确认的标题，段落只用于拆分强调色。默认字体读取本机 `~/Library/Fonts` 下的思源黑体 Bold 和 Heavy，也可用 `--bold-font` 和 `--heavy-font` 指定字体。
