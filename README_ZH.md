<h1 align="center">WANHE Studio Skill · 面向 AI Agent 的商业视觉画布、爆款视频拆解与免费工具包</h1>

<p align="center"><strong>一行接入 Claude Code / OpenAI Codex / OpenClaw / Cursor：免费提取多平台无水印视频、反推中英结构化提示词、生成广告合规带货脚本，并一键衔接到 WANHE Studio 无限画布。</strong></p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="skills/wanhe-studio/SKILL.md">Agent Skill 规范</a> ·
  <a href="https://ai.wanhe.info/verticals/studio/">WANHE Studio 独立官网</a> ·
  <a href="https://wanhe.info">在线画布工作台</a>
</p>

<p align="center"><img src="assets/hero-banner.jpg" alt="WANHE Studio 商业视觉画布" width="100%" /></p>

## 核心能力（纯 Python 标准库零依赖，直连 WANHE 免费低耗通道）

1. **多平台无水印视频解析 (`parse`)**：支持 TikTok、抖音、小红书等公开链接与中文分享口令，自动返回高清无水印同源流与画布复刻直链。
2. **图片反推结构化提示词 (`reverse-image`)**：拆解视觉风格、材质主体、镜头光影与中英可复刻 Prompt，适配 WANHE Studio、Seedance 2.0、GPT-Image、Flux 与 Midjourney。
3. **跨境合规带货脚本生成 (`viral`)**：内置 `HOOK_CONTRAST` / `FABE` / `PAS` 营销结构与 Meta/TikTok/Amazon 广告合规柔化策略，输出 3 组前 3 秒钩子、逐镜口播表与英文生成提示词。
4. **电商主图文案 OCR 与多语本地化 (`translate-image`)**：自动提取中文海报卖点，输出地道英/日/德/西/韩/法母语转化文案与无痕重绘提示词。

## 快速安装

```bash
npx skills add wanhelove-max/wanhe-studio-skill
```

或本地直接运行（无需 `pip install`）：

```bash
git clone https://github.com/wanhelove-max/wanhe-studio-skill.git
cd wanhe-studio-skill
python scripts/wanhe_studio.py health
```

## 相关入口
- **WANHE Studio 独立宣传官网 & 免费网页工具**：https://ai.wanhe.info/verticals/studio/
- **WANHE Studio 在线工作台（26+ 电商与短剧视觉工具）**：https://wanhe.info
- **WANHE AI 生态总站**：https://ai.wanhe.info/
