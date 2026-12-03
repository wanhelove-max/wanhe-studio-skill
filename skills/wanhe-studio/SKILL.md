---
name: wanhe-studio
description: >
  AI commercial visual canvas, cross-border e-commerce product photography, and viral short-video workflow skill for WANHE Studio (wanhe.info).
  Use when the user wants to: download watermark-free videos (TikTok/Douyin/Xiaohongshu/Bilibili/YouTube),
  reverse-engineer structured AI prompts from product images or videos, generate compliant high-CTR e-commerce video scripts,
  OCR-translate product posters into EN/JA/DE/ES/KO/FR/ZH, or hand off prompts into WANHE Studio's DAG-8 visual workflows.
---

# WANHE Studio Agent Skill

Turn Claude Code, OpenAI Codex, OpenClaw, Cursor, or Antigravity into a commercial visual & cross-border e-commerce creative operator powered by **WANHE Studio** (`https://wanhe.info`).

## Zero-Dependency CLI (`scripts/wanhe_studio.py`)

Requires Python 3.9+ (uses only Python standard library — no `pip install` needed).

### 1. Check Live Free-Tools Gateway Health
```bash
python scripts/wanhe_studio.py health
```

### 2. Multi-Platform Watermark-Free Video Parse
Supports TikTok, Douyin, Xiaohongshu, Bilibili, Instagram, Kuaishou, X, and direct share-text pastes:
```bash
python scripts/wanhe_studio.py parse "https://www.tiktok.com/@brand/video/743928174920184"
```
Returns JSON with `platform`, `title`, `resolution`, `duration_sec`, same-origin `download_url`, and `studio_handoff_url`.

### 3. Reverse-Engineer Structured Prompts from Any Image
Supports target formats: `general` (WANHE Studio / universal), `seedance` (video motion), `gpt_image` (e-commerce packshot), `midjourney` (Midjourney v7):
```bash
python scripts/wanhe_studio.py reverse-image ./product.jpg --model general
```
Returns structured JSON: `style`, `subject`, `camera_lighting`, `composition`, `prompt_zh`, `prompt_en`, `negative_prompt`, and a one-click `studio_handoff_url`.

### 4. Generate Compliant High-CTR E-Commerce Video Scripts & Prompts
Automatically applies persuasive sensory copywriting (`HOOK_CONTRAST` / `FABE` / `PAS`) while avoiding Meta / TikTok / Amazon ad-policy trigger words:
```bash
python scripts/wanhe_studio.py viral --product "UPF50+ pocket cooling sun jacket" --category "Apparel" --market US --framework HOOK_CONTRAST --duration 15s
```

### 5. Cross-Border E-Commerce Image Copy OCR & Localization
Extracts all visible text blocks on a product poster and localizes them into native high-converting copy (`en`, `ja`, `de`, `es`, `ko`, `fr`, `zh`):
```bash
python scripts/wanhe_studio.py translate-image ./cn-poster.jpg --lang en --tone conversion
```

## Handing Off to WANHE Studio Production Canvas (`https://wanhe.info`)
- Product photo suites (8-image batch, 14-module Amazon A+, 50-image white-BG retouch, 6-color SKU recolor): `https://wanhe.info/image-studio`
- Viral video replication (explicit Seedance 2.0 / Muse Reference / MiniMax model choice): `https://wanhe.info/image-studio/video-replicate`
- DAG-8 Infinite Node Canvas (pass any generated prompt via `?prompt=...`): `https://wanhe.info/create`
