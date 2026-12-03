<h1 align="center">WANHE Studio Skill: AI Commercial Visual Canvas, Viral Video Cloning &amp; Free Creative Tools for AI Agents</h1>

<p align="center"><strong>Extract watermark-free videos, reverse-engineer structured bilingual prompts from product images &amp; videos, generate ad-compliant scripts, and hand off directly into WANHE Studio's DAG-8 visual workflows.</strong></p>

<p align="center">
  <a href="#quick-start">Quick Start</a> ·
  <a href="#cli-examples">CLI Examples</a> ·
  <a href="skills/wanhe-studio/SKILL.md">Agent Skill Spec</a> ·
  <a href="https://ai.wanhe.info/verticals/studio/">Studio Portal</a> ·
  <a href="https://wanhe.info">Live Canvas</a> ·
  <a href="README_ZH.md">简体中文</a>
</p>

<p align="center">
  <a href="https://github.com/wanhelove-max/wanhe-studio-skill"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/wanhelove-max/wanhe-studio-skill?style=flat&amp;color=12382B" /></a>
  <a href="skills/wanhe-studio/SKILL.md"><img alt="Agent Skill" src="https://img.shields.io/badge/Agent%20Skill-Claude%20Code%20%7C%20Codex%20%7C%20OpenClaw-12382B?style=flat" /></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-0F9D68?style=flat" /></a>
</p>

<p align="center"><img src="assets/hero-banner.jpg" alt="WANHE Studio Commercial Visual Canvas & Free Tools" width="100%" /></p>

**WANHE Studio Skill** connects **Claude Code, OpenAI Codex, OpenClaw, Cursor, Antigravity, and Trae** directly to **WANHE Studio's zero-login free creative tools gateway** and **26+ commercial visual & e-commerce production workflows** at [`wanhe.info`](https://wanhe.info).

## Why WANHE Studio Skill

Four production-tested capabilities — zero API boilerplate, zero Python third-party dependencies, and transparent handoff into pay-as-you-go commercial generation.

<table>
<tr>
<td width="50%" valign="top">
  <img src="assets/product-set.jpg" alt="AI E-Commerce Product Photo Suites" width="100%" />
  <p><strong>1. Image &amp; Video Reverse Prompting (Free)</strong><br />
  Feed any winning product photo or reference shot to extract structured <code>Style / Subject / Camera / Lighting / Composition</code> plus bilingual prompts for Seedance, GPT-Image, Flux, and Midjourney.</p>
</td>
<td width="50%" valign="top">
  <img src="assets/model-look.jpg" alt="24+ Real Editorial Models" width="100%" />
  <p><strong>2. Multi-Platform Watermark-Free Video Parse (Free)</strong><br />
  Extract clean MP4 streams from TikTok, Douyin, Xiaohongshu, Instagram, and more — then pass them straight into storyboard reverse engineering or WANHE Studio video replication.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <img src="assets/aplus-detail.jpg" alt="Cross-Border A+ Copy Localization" width="100%" />
  <p><strong>3. Compliant E-Commerce Scripts &amp; Poster Translation (Free)</strong><br />
  Generate high-CTR 15s/30s scripts (HOOK_CONTRAST / FABE / PAS) avoiding Meta/TikTok/Amazon policy rejections, or OCR-localize Chinese product posters into EN/JA/DE/ES/KO/FR.</p>
</td>
<td width="50%" valign="top">
  <img src="assets/canvas-four-scenes.jpg" alt="DAG-8 Infinite Node Canvas" width="100%" />
  <p><strong>4. Seamless Handoff to 26+ Studio Workflows</strong><br />
  Every CLI response includes a ready-to-open <code>studio_handoff_url</code> carrying your prompt into WANHE Studio (<code>wanhe.info</code>) with explicit model choice and pay-as-you-go pricing (¥9.9+).</p>
</td>
</tr>
</table>

## Quick Start

### Install as an Agent Skill (Claude Code / Codex / OpenClaw / Cursor)

```bash
npx skills add wanhelove-max/wanhe-studio-skill
```

Or clone directly (zero pip dependencies — pure Python 3.9+ stdlib):

```bash
git clone https://github.com/wanhelove-max/wanhe-studio-skill.git
cd wanhe-studio-skill
python scripts/wanhe_studio.py health
```

## CLI Examples

### 1. Parse a Watermark-Free Video
```bash
python scripts/wanhe_studio.py parse "https://www.tiktok.com/@scout2015/video/6718335390845095173"
```

### 2. Reverse-Engineer Structured Prompts from a Reference Image
```bash
python scripts/wanhe_studio.py reverse-image ./assets/model-look.jpg --model seedance
```

### 3. Generate Compliant High-CTR E-Commerce Video Scripts
```bash
python scripts/wanhe_studio.py viral \
  --product "Pocket magnetic LED makeup mirror, 3 color temps" \
  --category "Beauty Tools" \
  --market US \
  --framework HOOK_CONTRAST \
  --duration 15s
```

### 4. Localize Product Poster Copy (Vision OCR + Native Rewrite)
```bash
python scripts/wanhe_studio.py translate-image ./assets/aplus-detail.jpg --lang en --tone conversion
```

## Links & Ecosystem
- **Standalone Studio Promo Portal & Free Web Tools**: https://ai.wanhe.info/verticals/studio/
- **Live WANHE Studio Production Canvas**: https://wanhe.info
- **WANHE AI Global Hub**: https://ai.wanhe.info/
- **License**: [MIT](LICENSE)
