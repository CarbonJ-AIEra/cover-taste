# cover-taste

从录屏或实拍视频中选取有辨识度的真实画面，叠加标题，制作适合内容发布的封面。人物头像和操作界面来自视频原片，标题颜色与渐变根据画面调整。


![九张真实视频封面示例](examples/00-gallery.jpg)

[查看九张原尺寸封面](#封面示例)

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

## 封面示例

以下九张来自不同主题的真实录屏。每张均为 3:4 竖版，保留视频中的人物画面。点击图片可查看原尺寸。

### AI 做 PPT

通过咖啡路演案例，展示使用 Agent 制作 PPT 的过程。顶部暖金色呼应画面中的咖啡杯。

[![AI 做 PPT](examples/01-agent-ppt.png)](examples/01-agent-ppt.png)

### Claude 官方 FDE 课程

保留课程页面和讲解者，浅紫色从录屏的背景中提取。

[![Claude 官方 FDE 课程学习指南](examples/02-claude-fde.png)](examples/02-claude-fde.png)

### 录屏工具和 AI 剪辑

展示录屏工具介绍页面，观众能直接看到视频讨论的工具。

[![我的录屏工具和 AI 剪辑方法](examples/03-screen-recording.png)](examples/03-screen-recording.png)

### AI 自媒体工作流

选取工作流介绍页面，用紫色标题与页面背景呼应。

[![我用 AI 搭建的自媒体工作流](examples/04-creator-workflow.png)](examples/04-creator-workflow.png)

### 可编辑 HTML 工具

保留工具的页面效果和录屏头像，标题强调「可以直接编辑」。

[![这套 HTML 工具可以直接编辑](examples/05-editable-html.png)](examples/05-editable-html.png)

### Codex 侧边栏整理

用深色的实际操作界面作为画面，突出正在整理的侧边栏。

[![Codex 侧边栏怎么整理](examples/06-codex-sidebar.png)](examples/06-codex-sidebar.png)

### AI 错题集

以错题集演示页面为背景，标题用画面里的暖橙色强调。

[![用 AI 一键生成错题集](examples/07-mistake-book.png)](examples/07-mistake-book.png)

### 子智能体

使用视频中讲解子智能体的原文页面，画面保留示意图和头像。

[![什么时候需要使用子智能体](examples/08-subagents.png)](examples/08-subagents.png)

### Codex 模型与思考等级

用讲解页面中的浅绿色强调标题，保留模型选择页面和头像。

[![Codex 模型和思考等级怎么选](examples/09-codex-models.png)](examples/09-codex-models.png)

## 文件说明

- [SKILL.md](SKILL.md) 是工作流程与标题确认规则。
- [layout.md](layout.md) 说明标题与画面排版配置。
- [scripts/render.py](scripts/render.py) 从视频原帧合成封面，需要 FFmpeg、Python 和 Pillow。

## 开源协议

本项目采用 [MIT License](LICENSE)。
