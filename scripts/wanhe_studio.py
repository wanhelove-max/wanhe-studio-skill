#!/usr/bin/env python3
"""WANHE Studio zero-dependency CLI for AI Agents (Claude Code / Codex / OpenClaw / Cursor).

Calls the live public WANHE Studio Free Tools API (https://studio.wanhe.info/api/free-tools/*)
using Python standard library only.
"""
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

API_BASE = os.getenv("WANHE_STUDIO_API", "https://studio.wanhe.info/api/free-tools").rstrip("/")


def _request(method: str, path: str, payload: dict | None = None, timeout: int = 60) -> dict:
    url = f"{API_BASE}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"User-Agent": "wanhe-studio-skill/1.0"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "ignore")
        try:
            detail = json.loads(body).get("detail", body)
        except Exception:
            detail = body
        raise SystemExit(f"HTTP {e.code}: {detail}")
    except Exception as e:
        raise SystemExit(f"Request error: {e}")


def _encode_image(path: str) -> str:
    p = Path(path).expanduser().resolve()
    if not p.is_file():
        raise SystemExit(f"File not found: {p}")
    mime, _ = mimetypes.guess_type(str(p))
    mime = mime or "image/jpeg"
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def main() -> None:
    parser = argparse.ArgumentParser(prog="wanhe_studio", description="WANHE Studio Agent Skill CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("health", help="Check live WANHE Studio Free Tools gateway status")

    p_parse = sub.add_parser("parse", help="Parse watermark-free video from TikTok/Douyin/Xiaohongshu/etc.")
    p_parse.add_argument("url", help="Public share URL or share text containing a URL")

    p_rev = sub.add_parser("reverse-image", help="Reverse-engineer structured bilingual prompts from an image")
    p_rev.add_argument("image", help="Path to local JPG/PNG/WebP image")
    p_rev.add_argument("--model", default="general", choices=["general", "midjourney", "seedance", "gpt_image"])
    p_rev.add_argument("--hint", default="", help="Optional extra creative focus")

    p_viral = sub.add_parser("viral", help="Generate compliant high-CTR e-commerce video scripts & prompts")
    p_viral.add_argument("--product", required=True, help="Product name & core selling points")
    p_viral.add_argument("--category", default="Cross-border E-Commerce")
    p_viral.add_argument("--market", default="US", choices=["US", "UK", "EU", "SEA", "JP", "CN"])
    p_viral.add_argument("--framework", default="HOOK_CONTRAST", choices=["HOOK_CONTRAST", "FABE", "PAS"])
    p_viral.add_argument("--duration", default="15s", choices=["15s", "30s"])

    p_tr = sub.add_parser("translate-image", help="OCR & localize cross-border e-commerce poster copy")
    p_tr.add_argument("image", help="Path to local product poster image")
    p_tr.add_argument("--lang", default="en", choices=["en", "ja", "de", "es", "ko", "fr", "zh"])
    p_tr.add_argument("--tone", default="conversion", choices=["conversion", "luxury", "minimal"])

    args = parser.parse_args()

    if args.cmd == "health":
        res = _request("GET", "/health", timeout=15)
    elif args.cmd == "parse":
        res = _request("POST", "/video-parse", {"url": args.url}, timeout=35)
    elif args.cmd == "reverse-image":
        res = _request(
            "POST",
            "/reverse-prompt",
            {
                "image_base64": _encode_image(args.image),
                "mode": "image",
                "target_model": args.model,
                "extra_hint": args.hint,
            },
            timeout=65,
        )
    elif args.cmd == "viral":
        res = _request(
            "POST",
            "/viral-prompt",
            {
                "product": args.product,
                "category": args.category,
                "market": args.market,
                "framework": args.framework,
                "duration": args.duration,
            },
            timeout=65,
        )
    elif args.cmd == "translate-image":
        res = _request(
            "POST",
            "/image-translate",
            {
                "image_base64": _encode_image(args.image),
                "target_lang": args.lang,
                "tone": args.tone,
            },
            timeout=65,
        )
    else:
        raise SystemExit(2)

    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
