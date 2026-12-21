"""Generate LightMem-Omni v3 horizontal brand lockups (light & dark variants).

Combines the left brand mark (`lightmem_ego_logo_crop.png`) with the approved
P1B v12 fused multimodal `LightMem-Omni` wordmark (composited from
`brand_wordmark_base.png` and a crisp Playwright-rendered vector SVG `Omni`):
  - `O`: minimalist dual-hemisphere brain in bold negative space
  - `m`: Wayfarer smart glasses with concentric rounded lower rims, 3-bar wave & 2-bar HUD
  - `n`: pure bold arch with 3 negative-space mouse button cuts + subtle scroll-wheel recess
  - `i`: warm gold 4-point AI sparkle star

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
OMNI_X = 745
OMNI_Y = 26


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


def to_dark_variant(img: Image.Image, has_taglines: bool = True) -> Image.Image:
    """Adapt light-mode RGBA wordmark base and taglines for GitHub dark (#0D1117)."""
    arr = np.array(img, dtype=np.float32)
    rgb = arr[..., :3]
    alpha = arr[..., 3:4]
    r, _, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    warm = np.clip((r - b) / 140.0, 0.0, 1.0)[..., None]

    h = arr.shape[0]
    if has_taglines:
        y_idx = np.arange(h)[:, None]
        is_tagline = y_idx > int(h * 0.64)
        is_line1 = is_tagline & (y_idx < int(h * 0.78))
        is_line2 = y_idx >= int(h * 0.78)
    else:
        is_line1 = np.zeros((h, 1), dtype=bool)
        is_line2 = np.zeros((h, 1), dtype=bool)

    lift_blue = 0.43 * (1.0 - warm) + 0.12 * warm
    rgb_blue = rgb * (1.0 - lift_blue) + 255.0 * lift_blue
    rgb_navy = np.array([184.0, 212.0, 245.0], dtype=np.float32)
    rgb_gray = np.array([148.0, 163.0, 184.0], dtype=np.float32)

    out_rgb = np.where(is_line1[..., None], rgb_navy, np.where(is_line2[..., None], rgb_gray, rgb_blue))
    out = np.concatenate([np.clip(out_rgb, 0, 255), alpha], axis=-1).astype(np.uint8)
    return Image.fromarray(out, mode="RGBA")


def mark_to_dark_variant(img: Image.Image) -> Image.Image:
    """Adapt the light-mode left brand mark for GitHub dark (#0D1117)."""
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


def trim_alpha(img: Image.Image, pad: int = 0, threshold: int = 10) -> Image.Image:
    arr = np.array(img)
    alpha = arr[..., 3]
    ys = np.where(alpha.max(axis=1) > threshold)[0]
    xs = np.where(alpha.max(axis=0) > threshold)[0]
    return img.crop((
        max(0, int(xs[0]) - pad),
        max(0, int(ys[0]) - pad),
        min(img.width, int(xs[-1]) + 1 + pad),
        min(img.height, int(ys[-1]) + 1 + pad),
    ))


def build_omni_svg_html(theme: str = "light") -> str:
    w, h = 374, 140
    if theme == "light":
        g0, g1, g2 = "#0FA4E8", "#0FB6F0", "#0BCCF6"
        s0, s1 = "#FFC238", "#FF8C1A"
    else:
        g0, g1, g2 = "#74B8FA", "#70D1FA", "#7CEBFF"
        s0, s1 = "#FFD35E", "#FF9F33"

    left_lens = (
        "M 127.8 74.0 C 127.8 67.0, 132.2 65.2, 140.0 65.2 H 155.0 "
        "C 162.8 65.2, 167.2 67.4, 167.2 74.0 V 76.5 "
        "C 167.2 88.2, 159.2 94.5, 147.5 94.5 C 135.8 94.5, 127.8 88.2, 127.8 76.5 Z"
    )
    right_lens = (
        "M 186.8 74.0 C 186.8 67.4, 191.2 65.2, 199.0 65.2 H 214.0 "
        "C 221.8 65.2, 226.2 67.0, 226.2 74.0 V 76.5 "
        "C 226.2 88.2, 218.2 94.5, 206.5 94.5 C 194.8 94.5, 186.8 88.2, 186.8 76.5 Z"
    )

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
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="omniGrad" gradientUnits="userSpaceOnUse" x1="0" y1="84" x2="{w}" y2="84">
      <stop offset="0%" stop-color="{g0}"/>
      <stop offset="50%" stop-color="{g1}"/>
      <stop offset="100%" stop-color="{g2}"/>
    </linearGradient>
    <linearGradient id="starGrad" gradientUnits="userSpaceOnUse" x1="333" y1="8" x2="366" y2="42">
      <stop offset="0%" stop-color="{s0}"/>
      <stop offset="100%" stop-color="{s1}"/>
    </linearGradient>

    <mask id="oBrainMask">
      <rect x="0" y="0" width="{w}" height="{h}" fill="white"/>
      <g fill="none" stroke="black" stroke-width="5.6" stroke-linecap="round" stroke-linejoin="round">
        <path d="M 52.0 50.5
                 C 43.0 43.5, 29.0 49.0, 28.5 61.5
                 C 20.5 65.5, 19.5 79.0, 26.5 85.5
                 C 20.5 93.5, 25.5 106.5, 35.5 108.0
                 C 38.5 117.5, 48.0 120.5, 52.0 115.0 Z"/>
        <path d="M 58.0 50.5
                 C 67.0 43.5, 81.0 49.0, 81.5 61.5
                 C 89.5 65.5, 90.5 79.0, 83.5 85.5
                 C 89.5 93.5, 84.5 106.5, 74.5 108.0
                 C 71.5 117.5, 62.0 120.5, 58.0 115.0 Z"/>
        <path d="M 41.5 62.5 C 38.0 67.5, 42.5 72.5, 49.0 72.5"/>
        <path d="M 38.0 95.0 C 42.0 89.0, 47.0 90.5, 50.5 93.5"/>
        <path d="M 68.5 62.5 C 72.0 67.5, 67.5 72.5, 61.0 72.5"/>
        <path d="M 72.0 95.0 C 68.0 89.0, 63.0 90.5, 59.5 93.5"/>
      </g>
    </mask>

    <mask id="mGlassesMask">
      <rect x="0" y="0" width="{w}" height="{h}" fill="white"/>
      <path d="{left_lens}" fill="black"/>
      <path d="{right_lens}" fill="black"/>
      <path d="M 136.5 139 V 98.5 C 138.8 102.0, 142.8 103.5, 147.5 103.5
               C 155.5 103.5, 162.5 101.8, 167.5 97.2 V 139 Z" fill="black"/>
      <path d="M 186.5 139 V 97.2 C 191.5 101.8, 198.5 103.5, 206.5 103.5
               C 211.2 103.5, 215.2 102.0, 217.5 98.5 V 139 Z" fill="black"/>
    </mask>

    <mask id="nMouseMask">
      <rect x="0" y="0" width="{w}" height="{h}" fill="white"/>
      <g fill="none" stroke="black" stroke-width="3.4" stroke-linecap="butt">
        <path d="M 287.5 55.0 V 80.5"/>
        <path d="M 248.0 91.5 Q 259.0 94.0 270.5 93.0"/>
        <path d="M 304.5 93.0 Q 316.0 94.0 327.0 91.5"/>
      </g>
      <rect x="284.1" y="61.5" width="6.8" height="12.2" rx="3.4" fill="black"/>
    </mask>
  </defs>

  <!-- O: Minimalist dual-hemisphere brain -->
  <ellipse cx="55" cy="84" rx="51.5" ry="53.0" fill="url(#omniGrad)" mask="url(#oBrainMask)"/>

  <!-- m: Wayfarer smart glasses with concentric rounded lower rims -->
  <path d="{left_lens}" fill="url(#omniGrad)" opacity="0.07"/>
  <path d="{right_lens}" fill="url(#omniGrad)" opacity="0.07"/>
  <path mask="url(#mGlassesMask)" fill="url(#omniGrad)"
        d="M 118 138 V 75.0
           C 118 62.0, 124.0 57.0, 136.0 57.0
           Q 147.5 56.5, 159.0 57.0
           C 168.8 57.3, 173.5 61.3, 177.0 67.7
           C 180.5 61.3, 185.2 57.3, 195.0 57.0
           Q 206.5 56.5, 218.0 57.0
           C 230.0 57.0, 236.0 62.0, 236.0 75.0
           V 138 Z"/>
  <g stroke="url(#omniGrad)" stroke-linecap="round" opacity="0.88">
    <path stroke-width="4.2" d="M 139.0 74.5 V 84.5 M 147.5 71.0 V 88.0 M 156.0 74.5 V 84.5"/>
    <path stroke-width="4.2" d="M 197.5 75.5 H 215.5 M 197.5 83.5 H 209.5"/>
  </g>

  <!-- n: Pure arch with 3 negative-space mouse button cuts + subtle scroll-wheel recess -->
  <path mask="url(#nMouseMask)" fill="url(#omniGrad)"
        d="M 249 138 V 93.0
           C 249 70.5, 265.0 56.5, 287.5 56.5
           C 310.0 56.5, 326.0 70.5, 326.0 93.0
           V 138 H 305.5 V 95.0
           C 305.5 84.0, 298.0 78.5, 287.5 78.5
           C 277.0 78.5, 269.5 84.0, 269.5 95.0
           V 138 Z"/>

  <!-- i: Stem + warm gold 4-point AI sparkle star -->
  <rect x="339" y="57" width="21" height="81" rx="1.5" fill="url(#omniGrad)"/>
  <path d="M 349.5 6.5
           C 350.3 19.0, 355.5 24.2, 368.0 25.0
           C 355.5 25.8, 350.3 31.0, 349.5 43.5
           C 348.7 31.0, 343.5 25.8, 331.0 25.0
           C 343.5 24.2, 348.7 19.0, 349.5 6.5 Z"
        fill="url(#starGrad)"/>
</svg>
</body>
</html>"""


def render_omni(page, theme: str) -> Image.Image:
    page.set_viewport_size({"width": 374, "height": 140})
    page.set_content(build_omni_svg_html(theme), wait_until="load")
    raw = page.screenshot(omit_background=True)
    im = Image.open(io.BytesIO(raw)).convert("RGBA")
    return im.resize((374, 140), Image.Resampling.LANCZOS)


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
    width, height = 1200, 80
    page.set_viewport_size({"width": width, "height": height})
    page.set_content(html, wait_until="load")
    raw = page.screenshot(omit_background=True)
    im = Image.open(io.BytesIO(raw)).convert("RGBA")
    return trim_alpha(im.resize((width, height), Image.Resampling.LANCZOS), pad=0, threshold=8)


def main() -> None:
    mark_src = trim_alpha(Image.open(FIGS_DIR / "lightmem_ego_logo_crop.png").convert("RGBA"), pad=0, threshold=10)
    base_l = Image.open(FIGS_DIR / "brand_wordmark_base.png").convert("RGBA")
    base_d = to_dark_variant(base_l, has_taglines=True)

    line1_text = "YOUR AI MEMORY FOR EVERYDAY LIFE"
    line2_text = "Streaming multimodal memory for glasses, web, and desktop agents"

    with sync_playwright() as p:
        browser = launch_browser(p)
        ctx = browser.new_context(device_scale_factor=3)
        page = ctx.new_page()
        omni_l = render_omni(page, "light")
        omni_d = render_omni(page, "dark")
        l1_light = render_text_line(page, line1_text, font_size=24, font_weight=700, color="#123B6B", letter_spacing="1.6px")
        l1_dark = render_text_line(page, line1_text, font_size=24, font_weight=700, color="#B8D4F5", letter_spacing="1.6px")
        l2_light = render_text_line(page, line2_text, font_size=21, font_weight=400, color="#6B7A8D", letter_spacing="0px")
        l2_dark = render_text_line(page, line2_text, font_size=21, font_weight=400, color="#94A3B8", letter_spacing="0px")
        browser.close()

    full_l = base_l.copy()
    full_l.alpha_composite(omni_l, (OMNI_X, OMNI_Y))
    wm_l = trim_alpha(full_l.crop((0, 0, full_l.width, int(full_l.height * 0.62))), pad=0, threshold=10)

    full_d = base_d.copy()
    full_d.alpha_composite(omni_d, (OMNI_X, OMNI_Y))
    wm_d = trim_alpha(full_d.crop((0, 0, full_d.width, int(full_d.height * 0.62))), pad=0, threshold=10)

    mark_hero_l = resize_to_height(mark_src, 250)
    mark_hero_d = mark_to_dark_variant(mark_hero_l)
    wm_hero_l = resize_to_height(wm_l, 92)
    wm_hero_d = resize_to_height(wm_d, 92)

    def compose_hero(mark_img: Image.Image, wm_img: Image.Image, l1_img: Image.Image, l2_img: Image.Image) -> Image.Image:
        pad = 34
        gap = 72
        right_x = pad + mark_img.width + gap
        right_w = max(wm_img.width, l1_img.width + 2, l2_img.width + 3)
        canvas_w = right_x + right_w + pad
        canvas_h = max(318, mark_img.height + pad * 2)
        canvas = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
        canvas.alpha_composite(mark_img, (pad, (canvas_h - mark_img.height) // 2))
        canvas.alpha_composite(wm_img, (right_x, 70))
        canvas.alpha_composite(l1_img, (right_x + 2, 188))
        canvas.alpha_composite(l2_img, (right_x + 3, 225))
        return canvas

    hero_l = compose_hero(mark_hero_l, wm_hero_l, l1_light, l2_light)
    hero_d = compose_hero(mark_hero_d, wm_hero_d, l1_dark, l2_dark)

    mark_cmp_l = resize_to_height(mark_src, 124)
    mark_cmp_d = mark_to_dark_variant(mark_cmp_l)
    wm_cmp_l = resize_to_height(wm_l, 56)
    wm_cmp_d = resize_to_height(wm_d, 56)

    def compose_compact(mark_img: Image.Image, wm_img: Image.Image) -> Image.Image:
        gap = 28
        canvas_w = mark_img.width + gap + wm_img.width
        canvas_h = 124
        canvas = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
        canvas.alpha_composite(mark_img, (0, 0))
        canvas.alpha_composite(wm_img, (mark_img.width + gap, (canvas_h - wm_img.height) // 2))
        return trim_alpha(canvas, pad=0, threshold=6)

    cmp_l = compose_compact(mark_cmp_l, wm_cmp_l)
    cmp_d = compose_compact(mark_cmp_d, wm_cmp_d)

    outputs = [
        ("hero_lockup_omni_v3.png", hero_l),
        ("hero_lockup_omni_v3_dark.png", hero_d),
        ("lockup_compact_omni_v3.png", cmp_l),
        ("lockup_compact_omni_v3_dark.png", cmp_d),
    ]
    for name, im in outputs:
        im.save(FIGS_DIR / name)
        print(f"Wrote {FIGS_DIR / name} ({im.size[0]}x{im.size[1]})")


if __name__ == "__main__":
    main()
