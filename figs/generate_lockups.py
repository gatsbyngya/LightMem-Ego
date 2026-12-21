"""Generate LightMem-Omni hero and compact brand lockups (light & dark variants).

Uses the existing brand source PNGs in this directory (`lightmem_ego_logo_crop.png`
and `lightmem_ego_crop.png`) plus Playwright Chromium to render crisp anti-aliased
typography (`Century Gothic` for the geometric `Omni` suffix and `Segoe UI` / Arial
for the tagline lines).

Usage:
    python figs/generate_lockups.py
"""

from __future__ import annotations

import io
import os
from pathlib import Path

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

FIGS_DIR = Path(__file__).resolve().parent


def trim_alpha(img: Image.Image, threshold: int = 10) -> Image.Image:
    arr = np.array(img)
    alpha = arr[..., 3]
    ys = np.where(alpha.max(axis=1) > threshold)[0]
    xs = np.where(alpha.max(axis=0) > threshold)[0]
    return img.crop((int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1))


def trim_alpha_x(img: Image.Image, threshold: int = 8) -> Image.Image:
    arr = np.array(img)
    alpha = arr[..., 3]
    xs = np.where(alpha.max(axis=0) > threshold)[0]
    return img.crop((int(xs[0]), 0, int(xs[-1]) + 1, img.height))


def to_dark_variant(img: Image.Image) -> Image.Image:
    arr = np.array(img, dtype=np.float32)
    rgb = arr[..., :3]
    alpha = arr[..., 3:4]
    r, b = rgb[..., 0], rgb[..., 2]
    warm = np.clip((r - b) / 180.0, 0.0, 1.0)[..., None]
    lift = 0.47 * (1.0 - warm) + 0.12 * warm
    rgb_dark = rgb * (1.0 - lift) + 255.0 * lift
    out = np.concatenate([np.clip(rgb_dark, 0, 255), alpha], axis=-1).astype(np.uint8)
    return Image.fromarray(out, mode="RGBA")


def resize_to_height(img: Image.Image, target_h: int) -> Image.Image:
    w, h = img.size
    target_w = max(1, round(w * target_h / h))
    return img.resize((target_w, target_h), Image.Resampling.LANCZOS)


def launch_browser(playwright):
    """Launch Playwright's default Chromium, falling back to local installs if needed."""
    try:
        return playwright.chromium.launch()
    except Exception:
        candidates: list[Path] = []
        local_app_data = os.environ.get("LOCALAPPDATA")
        if local_app_data:
            pw_root = Path(local_app_data) / "ms-playwright"
            if pw_root.is_dir():
                for chrome_exe in sorted(pw_root.glob("chromium-*/chrome-win64/chrome.exe"), reverse=True):
                    candidates.append(chrome_exe)
                for shell_exe in sorted(
                    pw_root.glob("chromium_headless_shell-*/chrome-headless-shell-win64/chrome-headless-shell.exe"),
                    reverse=True,
                ):
                    candidates.append(shell_exe)
        candidates.extend(
            [
                Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
                Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
                Path("/usr/bin/google-chrome"),
                Path("/usr/bin/chromium"),
                Path("/usr/bin/chromium-browser"),
            ]
        )
        for exe in candidates:
            if exe.is_file():
                return playwright.chromium.launch(executable_path=str(exe))
        raise


def render_html_transparent(page, html: str, width: int, height: int) -> Image.Image:
    page.set_viewport_size({"width": width, "height": height})
    page.set_content(html, wait_until="load")
    raw = page.screenshot(omit_background=True)
    im = Image.open(io.BytesIO(raw)).convert("RGBA")
    return im.resize((width, height), Image.Resampling.LANCZOS)


def build_omni_svg_html(width: int = 420, height: int = 163) -> str:
    """Render 'Omni' with Century Gothic geometric sans-serif matching original '-Ego' metrics."""
    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  html, body {{ margin: 0; padding: 0; background: transparent; overflow: hidden; }}
  svg {{ display: block; }}
</style>
</head>
<body>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <defs>
    <linearGradient id="omniGrad" gradientUnits="userSpaceOnUse" x1="0" y1="125" x2="345" y2="20">
      <stop offset="0%" stop-color="#0364E8"/>
      <stop offset="52%" stop-color="#02B2F8"/>
      <stop offset="100%" stop-color="#03D0F9"/>
    </linearGradient>
  </defs>
  <text x="6" y="119"
        font-family="Century Gothic, sans-serif"
        font-size="130"
        font-weight="400"
        letter-spacing="-1"
        fill="url(#omniGrad)">Omni</text>
</svg>
</body>
</html>"""


def render_text_line(
    page, text: str, font_size: int, font_weight: int, color: str, letter_spacing: str = "0px"
) -> Image.Image:
    html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  html, body {{ margin: 0; padding: 0; background: transparent; overflow: hidden; }}
  .line {{
    display: inline-block;
    padding: 8px 16px;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: {font_size}px;
    font-weight: {font_weight};
    letter-spacing: {letter_spacing};
    color: {color};
    line-height: 1.2;
    white-space: nowrap;
  }}
</style>
</head>
<body><span class="line">{text}</span></body>
</html>"""
    im = render_html_transparent(page, html, 1200, 80)
    return trim_alpha(im, threshold=8)


def main() -> None:
    mark_src = trim_alpha(Image.open(FIGS_DIR / "lightmem_ego_logo_crop.png").convert("RGBA"), threshold=10)
    full_src = Image.open(FIGS_DIR / "lightmem_ego_crop.png").convert("RGBA")
    # Wordmark band y=[565, 728], LightMem- prefix spans x=[29, 856]
    prefix = full_src.crop((29, 565, 856, 728))

    with sync_playwright() as p:
        browser = launch_browser(p)
        context = browser.new_context(device_scale_factor=2)
        page = context.new_page()

        omni_img = render_html_transparent(page, build_omni_svg_html(420, 163), 420, 163)
        omni_trim = trim_alpha_x(omni_img, threshold=6)
        gap_dash_to_o = 13
        wm_h = prefix.height
        wm_w = prefix.width + gap_dash_to_o + omni_trim.width
        wordmark_raw = Image.new("RGBA", (wm_w, wm_h), (0, 0, 0, 0))
        wordmark_raw.alpha_composite(prefix, (0, 0))
        wordmark_raw.alpha_composite(omni_trim, (prefix.width + gap_dash_to_o, 0))
        wordmark = trim_alpha(wordmark_raw, threshold=10)

        line1_text = "YOUR AI MEMORY FOR EVERYDAY LIFE"
        line2_text = "Streaming multimodal memory for glasses, web, and desktop agents"

        l1_light = render_text_line(page, line1_text, font_size=24, font_weight=700, color="#123B6B", letter_spacing="1.6px")
        l1_dark = render_text_line(page, line1_text, font_size=24, font_weight=700, color="#A9C9EC", letter_spacing="1.6px")
        l2_light = render_text_line(page, line2_text, font_size=21, font_weight=400, color="#6B7A8D", letter_spacing="0px")
        l2_dark = render_text_line(page, line2_text, font_size=21, font_weight=400, color="#8B9AAB", letter_spacing="0px")

        browser.close()

    mark_hero_l = resize_to_height(mark_src, 250)
    mark_hero_d = to_dark_variant(mark_hero_l)
    wm_hero_l = resize_to_height(wordmark, 70)
    wm_hero_d = to_dark_variant(wm_hero_l)

    def compose_hero(mark_img, wm_img, l1_img, l2_img) -> Image.Image:
        pad = 34
        gap = 77
        right_x = pad + mark_img.width + gap
        right_w = max(wm_img.width, l1_img.width, l2_img.width)
        canvas_w = right_x + right_w + pad
        canvas_h = max(318, mark_img.height + pad * 2)
        canvas = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
        mark_y = (canvas_h - mark_img.height) // 2
        canvas.alpha_composite(mark_img, (pad, mark_y))
        canvas.alpha_composite(wm_img, (right_x, 85))
        canvas.alpha_composite(l1_img, (right_x + 1, 187))
        canvas.alpha_composite(l2_img, (right_x + 2, 224))
        return canvas

    hero_l = compose_hero(mark_hero_l, wm_hero_l, l1_light, l2_light)
    hero_d = compose_hero(mark_hero_d, wm_hero_d, l1_dark, l2_dark)

    mark_cmp_l = resize_to_height(mark_src, 124)
    mark_cmp_d = to_dark_variant(mark_cmp_l)
    wm_cmp_l = resize_to_height(wordmark, 52)
    wm_cmp_d = to_dark_variant(wm_cmp_l)

    def compose_compact(mark_img, wm_img) -> Image.Image:
        gap = 30
        canvas_w = mark_img.width + gap + wm_img.width
        canvas_h = 124
        canvas = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
        canvas.alpha_composite(mark_img, (0, 0))
        canvas.alpha_composite(wm_img, (mark_img.width + gap, (canvas_h - wm_img.height) // 2))
        return trim_alpha(canvas, threshold=6)

    cmp_l = compose_compact(mark_cmp_l, wm_cmp_l)
    cmp_d = compose_compact(mark_cmp_d, wm_cmp_d)

    hero_l.save(FIGS_DIR / "hero_lockup_omni.png")
    hero_d.save(FIGS_DIR / "hero_lockup_omni_dark.png")
    cmp_l.save(FIGS_DIR / "lockup_compact_omni.png")
    cmp_d.save(FIGS_DIR / "lockup_compact_omni_dark.png")

    for name, im in [
        ("hero_lockup_omni.png", hero_l),
        ("hero_lockup_omni_dark.png", hero_d),
        ("lockup_compact_omni.png", cmp_l),
        ("lockup_compact_omni_dark.png", cmp_d),
    ]:
        print(f"Wrote {FIGS_DIR / name} ({im.size[0]}x{im.size[1]})")


if __name__ == "__main__":
    main()
