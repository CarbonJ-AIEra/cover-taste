# cover-taste

从录屏或实拍视频中选取有辨识度的真实画面，叠加标题，制作适合内容发布的封面。人物头像和操作界面来自视频原片，标题颜色与渐变根据画面调整。

![九张真实视频封面示例](examples/00-gallery.jpg)

## 安装

将仓库克隆到 Codex 的 Skills 目录。

```bash
mkdir -p ~/.codex/skills
git clone https://github.com/CarbonJ-AIEra/cover-taste.git ~/.codex/skills/cover-taste
```

准备 FFmpeg、Python 3 和 Pillow。macOS 可以使用 Homebrew 安装 FFmpeg，Pillow 可安装在自己的 Python 环境中。

```bash
brew install ffmpeg
python3 -m pip install Pillow
```

脚本默认使用 `~/Library/Fonts` 中的思源黑体 Bold 和 Heavy。可从思源黑体项目安装这两个字重，也可以在运行脚本时通过 `--bold-font` 和 `--heavy-font` 指定其他中文字体文件。 [思源黑体](https://github.com/adobe-fonts/source-han-sans)

安装后在新会话中调用 `$cover-taste`，并提供视频路径。

## 使用方法

把视频路径或录屏工程交给 Codex，说明主题并说「用 cover-taste 做封面」。

1. **确认标题**。先根据字幕、文稿或视频主题提供候选，和你确认最终标题。标题默认不用标点。
2. **挑选画面**。从视频里寻找能代表主题、头像清楚的画面，尽量选没有字幕和弹窗遮挡的时刻。
3. **制作封面**。根据画面取色，为标题加重点色，在顶部用渐变衬托文字。保留原片头像和主要内容。
4. **检查并交付**。逐张检查标题、人物、画幅和缩小后的可读性，再提供成品文件。

默认制作 4:3、3:4、16:9 三种画幅。也可以指定只做其中一种。3:4 的默认尺寸是 1200 × 1600，适合竖版封面。

在 Codex 中可以这样提出需求：

> 用 cover-taste 给这个视频做一张 3:4 竖版封面，先帮我想几个标题。

## 文件说明

- [SKILL.md](SKILL.md) 是工作流程与标题确认规则。
- [layout.md](layout.md) 说明标题与画面排版配置。
- [scripts/render.py](scripts/render.py) 从视频原帧合成封面，需要 FFmpeg、Python 和 Pillow。

## 开源协议

本项目采用 [MIT License](LICENSE)。
