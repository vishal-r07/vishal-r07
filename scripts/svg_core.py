"""Shared SVG primitives, color palette, pixel-art helpers, and formatting utilities."""

from __future__ import annotations

import html
import math
from typing import Dict, Iterable, List, Sequence, Tuple

PALETTE = {
    "bg_void": "#050811",
    "bg_panel": "#0A1224",
    "bg_card": "#0E1830",
    "bg_elevated": "#132142",
    "border_dim": "#1E3563",
    "cyan": "#00D9FF",
    "emerald": "#00FFA3",
    "orange": "#FF6B35",
    "gold": "#FFB800",
    "purple": "#9D4EDD",
    "pink": "#FF2A85",
    "red": "#FF3B5C",
    "blue": "#3B82F6",
    "text_bright": "#F1F5F9",
    "text_muted": "#94A3B8",
    "text_dim": "#475569",
}

FONT_MONO = "'Courier New', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
FONT_SANS = "'Segoe UI', system-ui, -apple-system, BlinkMacSystemFont, sans-serif"


def esc(text: str) -> str:
    """Escape XML special characters safely."""
    return html.escape(str(text), quote=True)


def svg_header(width: int, height: int, title: str, css: str = "", defs: str = "") -> str:
    """Build a complete standards-compliant SVG opening header."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="100%" height="{height}" role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"  <defs>\n"
        f"    <filter id=\"glow-cyan\" x=\"-30%\" y=\"-30%\" width=\"160%\" height=\"160%\">\n"
        f"      <feGaussianBlur stdDeviation=\"3.2\" result=\"blur\"/>\n"
        f"      <feMerge><feMergeNode in=\"blur\"/><feMergeNode in=\"SourceGraphic\"/></feMerge>\n"
        f"    </filter>\n"
        f"    <filter id=\"glow-strong\" x=\"-40%\" y=\"-40%\" width=\"180%\" height=\"180%\">\n"
        f"      <feGaussianBlur stdDeviation=\"5.5\" result=\"blur\"/>\n"
        f"      <feMerge><feMergeNode in=\"blur\"/><feMergeNode in=\"SourceGraphic\"/></feMerge>\n"
        f"    </filter>\n"
        f"    <pattern id=\"scanlines\" width=\"4\" height=\"4\" patternUnits=\"userSpaceOnUse\">\n"
        f"      <rect width=\"4\" height=\"2\" fill=\"#000000\" fill-opacity=\"0.14\"/>\n"
        f"    </pattern>\n"
        f"    <pattern id=\"grid-dots\" width=\"24\" height=\"24\" patternUnits=\"userSpaceOnUse\">\n"
        f"      <circle cx=\"2\" cy=\"2\" r=\"0.9\" fill=\"#1E3563\" fill-opacity=\"0.55\"/>\n"
        f"    </pattern>\n"
        f"{defs}"
        f"  </defs>\n"
        f"  <style>\n"
        f"    .mono {{ font-family: {FONT_MONO}; }}\n"
        f"    .sans {{ font-family: {FONT_SANS}; }}\n"
        f"{css}\n"
        f"  </style>\n"
    )


def render_pixel_sprite(
    rows: Sequence[str],
    color_map: Dict[str, str],
    x0: float,
    y0: float,
    pixel: float = 4.0,
    cls: str = "",
    group_id: str = "",
) -> List[str]:
    """Convert an ASCII pixel matrix into merged horizontal <rect> elements for crisp SVG rendering."""
    lines: List[str] = []
    attrs = []
    if group_id:
        attrs.append(f'id="{esc(group_id)}"')
    if cls:
        attrs.append(f'class="{esc(cls)}"')
    attr_str = (" " + " ".join(attrs)) if attrs else ""
    lines.append(f"  <g{attr_str}>")

    for r_idx, row in enumerate(rows):
        c_idx = 0
        n = len(row)
        while c_idx < n:
            ch = row[c_idx]
            if ch in (".", " ") or ch not in color_map:
                c_idx += 1
                continue
            run_len = 1
            while c_idx + run_len < n and row[c_idx + run_len] == ch:
                run_len += 1
            rx = x0 + c_idx * pixel
            ry = y0 + r_idx * pixel
            rw = run_len * pixel
            fill = color_map[ch]
            lines.append(
                f'    <rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{pixel:.1f}" fill="{fill}"/>'
            )
            c_idx += run_len
    lines.append("  </g>")
    return lines


def hud_corner_brackets(x: float, y: float, w: float, h: float, size: float = 16, color: str = "#00D9FF") -> List[str]:
    """Generate futuristic HUD corner brackets around a panel."""
    x2, y2 = x + w, y + h
    paths = [
        f"M {x} {y + size} L {x} {y} L {x + size} {y}",
        f"M {x2 - size} {y} L {x2} {y} L {x2} {y + size}",
        f"M {x} {y2 - size} L {x} {y2} L {x + size} {y2}",
        f"M {x2 - size} {y2} L {x2} {y2} L {x2} {y2 - size}",
    ]
    return [
        f'  <path d="{p}" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="square"/>'
        for p in paths
    ]


def starfield_layer(width: int, height: int, count: int = 55, seed: int = 42) -> List[str]:
    """Deterministic twinkling starfield particles."""
    lines = ['  <g id="starfield">']
    val = seed
    colors = ["#00D9FF", "#00FFA3", "#F1F5F9", "#FFB800", "#9D4EDD"]
    for i in range(count):
        val = (val * 1103515245 + 12345) & 0x7FFFFFFF
        sx = (val % (width - 20)) + 10
        val = (val * 1103515245 + 12345) & 0x7FFFFFFF
        sy = (val % (height - 20)) + 10
        val = (val * 1103515245 + 12345) & 0x7FFFFFFF
        r = 0.8 + (val % 14) / 10.0
        col = colors[i % len(colors)]
        dur = 2.2 + (i % 7) * 0.55
        begin = (i % 9) * 0.35
        lines.append(
            f'    <circle cx="{sx}" cy="{sy}" r="{r:.1f}" fill="{col}" opacity="0.25">'
            f'<animate attributeName="opacity" values="0.15;0.9;0.15" dur="{dur:.2f}s" '
            f'begin="{begin:.2f}s" repeatCount="indefinite"/>'
            f"</circle>"
        )
    lines.append("  </g>")
    return lines


def hex_polygon_points(cx: float, cy: float, radii: Sequence[float], start_deg: float = -90.0) -> str:
    """Compute SVG polygon points string for radar/hexagon charts."""
    pts: List[str] = []
    n = len(radii)
    for i, r in enumerate(radii):
        ang = math.radians(start_deg + i * (360.0 / n))
        px = cx + r * math.cos(ang)
        py = cy + r * math.sin(ang)
        pts.append(f"{px:.1f},{py:.1f}")
    return " ".join(pts)
