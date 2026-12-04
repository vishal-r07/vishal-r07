"""Generators for 05-boss-battles-trophies.svg, 06-tech-skill-tree.svg, 07-competitive-telemetry.svg, 08-footer-wave.svg."""

from __future__ import annotations

import math
from typing import List, Tuple
from svg_core import (
    esc,
    hud_corner_brackets,
    render_pixel_sprite,
    starfield_layer,
    svg_header,
)


def build_trophies_svg() -> str:
    W, H = 1200, 360
    css = """
    @keyframes sheenSweep {
      0%   { transform: translateX(-260px) skewX(-22deg); opacity: 0; }
      20%  { opacity: 0.45; }
      45%  { transform: translateX(300px) skewX(-22deg); opacity: 0; }
      100% { transform: translateX(300px) skewX(-22deg); opacity: 0; }
    }
    @keyframes floatIcon {
      0%, 100% { transform: translateY(0px); }
      50%      { transform: translateY(-5px); }
    }
    .sheen { animation: sheenSweep 5.5s ease-in-out infinite; }
    .float-icon { animation: floatIcon 2.8s ease-in-out infinite; }
    """

    defs = """
    <linearGradient id="hallBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050812"/>
      <stop offset="100%" stop-color="#0C142B"/>
    </linearGradient>
    <linearGradient id="sheenGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    """

    out: List[str] = [svg_header(W, H, "Hall of Fame - Bosses Defeated and Certifications", css, defs)]
    out.append(f'  <rect width="{W}" height="{H}" rx="18" fill="url(#hallBg)" stroke="#1E3563" stroke-width="1.5"/>')
    out.extend(starfield_layer(W, H, count=34, seed=313))

    # Header bar
    out.append('  <rect x="24" y="18" width="1152" height="38" rx="8" fill="#081124" stroke="#FFB800" stroke-opacity="0.5"/>')
    out.append('  <text x="44" y="42" class="mono" font-size="13.5" font-weight="bold" fill="#FFB800">🏆 HALL OF FAME // BOSS BATTLES CLEARED</text>')
    out.append('  <text x="1156" y="42" text-anchor="end" class="mono" font-size="11.5" fill="#00FFA3">TOTAL ACHIEVEMENTS: 5 UNLOCKED</text>')

    trophy_sprite = [
        ".YYYYYYYY.",
        "YYYYYYYYYY",
        "YY.YYYY.YY",
        ".Y.YYYY.Y.",
        "...YYYY...",
        "....YY....",
        "...YYYY...",
        "..DDDDDD..",
    ]
    crown_sprite = [
        "Y...YY...Y",
        "YY.YYYY.YY",
        "YYYYYYYYYY",
        "YBYBYYBYBY",
        "YYYYYYYYYY",
        "DDDDDDDDDD",
    ]
    star_sprite = [
        "....YY....",
        "...YYYY...",
        "YYYYYYYYYY",
        ".YYYYYYYY.",
        "..YYYYYY..",
        ".YYY..YYY.",
        "YY......YY",
    ]

    cards = [
        ("CARBONX", "VEGATHON", "WINNER", "C-DAC • MAR 2026", "+5000 XP", "#FFB800", crown_sprite, 0.0),
        ("PRAGYAN '26", "SPACE & TECH", "WINNER", "NIT TRICHY • FEB 2026", "+4500 XP", "#00D9FF", trophy_sprite, 0.9),
        ("IEEE PEGASUS", "4.0 HARDWARE", "1ST PLACE", "MIT KOCHI • JAN 2026", "+4200 XP", "#00FFA3", trophy_sprite, 1.8),
        ("SMART INDIA", "HACKATHON '25", "FINALIST", "AICTE • 2025", "+3500 XP", "#9D4EDD", star_sprite, 2.7),
        ("MANDARIN N2", "TOCFL CERT", "CERTIFIED", "TOCFL • LANGUAGE", "+3000 XP", "#FF2A85", star_sprite, 3.6),
    ]

    card_w = 214
    gap = 20
    x_start = 25

    for idx, (t1, t2, rank, meta, xp, col, sprite, delay) in enumerate(cards):
        cx = x_start + idx * (card_w + gap)
        cy = 72
        ch = 264
        clip_id = f"cardClip{idx}"
        out.append(f'  <clipPath id="{clip_id}"><rect x="{cx}" y="{cy}" width="{card_w}" height="{ch}" rx="12"/></clipPath>')
        out.append(f'  <g clip-path="url(#{clip_id})">')
        out.append(f'    <rect x="{cx}" y="{cy}" width="{card_w}" height="{ch}" rx="12" fill="#091328" stroke="{col}" stroke-width="1.8" stroke-opacity="0.78"/>')
        # Top colored banner
        out.append(f'    <rect x="{cx}" y="{cy}" width="{card_w}" height="42" fill="{col}" fill-opacity="0.16"/>')
        out.append(f'    <text x="{cx + card_w / 2:.1f}" y="{cy + 26}" text-anchor="middle" class="mono" font-size="11.5" font-weight="bold" fill="{col}">{esc(rank)}</text>')

        # Floating Pixel Icon
        out.append(f'    <g class="float-icon" style="animation-delay: {delay:.1f}s;">')
        out.append(f'      <circle cx="{cx + card_w / 2:.1f}" cy="{cy + 94}" r="34" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-opacity="0.45"/>')
        px_x = cx + card_w / 2 - 20
        px_y = cy + 78
        out.extend(render_pixel_sprite(sprite, {"Y": col, "B": "#FFFFFF", "D": "#94A3B8"}, px_x, px_y, pixel=4))
        out.append("    </g>")

        # Titles & Metadata
        out.append(f'    <text x="{cx + card_w / 2:.1f}" y="{cy + 158}" text-anchor="middle" class="sans" font-size="15.5" font-weight="800" fill="#F1F5F9">{esc(t1)}</text>')
        out.append(f'    <text x="{cx + card_w / 2:.1f}" y="{cy + 178}" text-anchor="middle" class="sans" font-size="13.5" font-weight="700" fill="{col}">{esc(t2)}</text>')
        out.append(f'    <line x1="{cx + 22}" y1="{cy + 194}" x2="{cx + card_w - 22}" y2="{cy + 194}" stroke="#1E3563"/>')
        out.append(f'    <text x="{cx + card_w / 2:.1f}" y="{cy + 214}" text-anchor="middle" class="mono" font-size="10" fill="#94A3B8">{esc(meta)}</text>')
        out.append(f'    <rect x="{cx + 52}" y="{cy + 228}" width="110" height="22" rx="11" fill="#050811" stroke="{col}" stroke-opacity="0.7"/>')
        out.append(f'    <text x="{cx + card_w / 2:.1f}" y="{cy + 243}" text-anchor="middle" class="mono" font-size="10.5" font-weight="bold" fill="{col}">{esc(xp)}</text>')

        # Animated holographic sheen sweep
        out.append(f'    <rect x="{cx}" y="{cy}" width="68" height="{ch}" fill="url(#sheenGrad)" class="sheen" style="animation-delay: {delay:.1f}s;"/>')
        out.append("  </g>")
    out.append("</svg>")
    return "\n".join(out)


def build_skill_tree_svg() -> str:
    W, H = 1200, 440
    css = """
    @keyframes busFlow {
      from { stroke-dashoffset: 180; }
      to   { stroke-dashoffset: 0; }
    }
    .bus-flow { stroke-dasharray: 14 76; animation: busFlow 2.2s linear infinite; }
    """
    defs = """
    <linearGradient id="treeBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#050914"/>
      <stop offset="100%" stop-color="#0A1329"/>
    </linearGradient>
    """

    out: List[str] = [svg_header(W, H, "RPG Tech Skill Tree - Hardware Code and CAD", css, defs)]
    out.append(f'  <rect width="{W}" height="{H}" rx="18" fill="url(#treeBg)" stroke="#1E3563" stroke-width="1.5"/>')
    out.append(f'  <rect x="14" y="14" width="{W - 28}" height="{H - 28}" rx="14" fill="url(#grid-dots)"/>')

    # Root Node: CORE ENGINE
    out.append('  <rect x="450" y="22" width="300" height="44" rx="22" fill="#0D1D3B" stroke="#00D9FF" stroke-width="2" filter="url(#glow-cyan)"/>')
    out.append('  <text x="600" y="49" text-anchor="middle" class="mono" font-size="14" font-weight="bold" fill="#00D9FF">⚡ SKILL TREE // VISHAL TECH ARSENAL</text>')

    branches = [
        (
            "HARDWARE &amp; EMBEDDED",
            205,
            "#FF3B5C",
            [
                ("ESP32", "WiFi / BLE / IoT", 96),
                ("STM32", "ARM Cortex-M DSP", 94),
                ("FPGA Board", "Hardware Logic", 89),
                ("Jetson Nano", "Edge AI / CUDA", 91),
                ("Arduino", "Rapid Prototyping", 98),
            ],
        ),
        (
            "PROGRAMMING &amp; RTL",
            600,
            "#00D9FF",
            [
                ("C / Embedded C", "Bare-Metal Drivers", 96),
                ("C++", "DSA &amp; Firmware", 93),
                ("Python", "AI / CV / Automation", 94),
                ("Verilog / SV", "RTL Design &amp; TB", 88),
                ("Java &amp; Web", "OOP / Front-End", 85),
            ],
        ),
        (
            "CAD, RF &amp; SIMULATION",
            995,
            "#FFB800",
            [
                ("Altium Designer", "Multi-Layer PCB", 91),
                ("CST Studio", "RF &amp; Antenna Sim", 88),
                ("Proteus", "Circuit &amp; MCU Sim", 92),
                ("OpenSCAD", "Parametric 3D", 87),
                ("AutoCAD", "2D/3D Drafting", 86),
            ],
        ),
    ]

    # Bus lines from root to 3 branch headers
    for btitle, bx, bcol, _ in branches:
        path_d = f"M 600 66 L 600 94 L {bx} 94 L {bx} 122"
        out.append(f'  <path d="{path_d}" fill="none" stroke="#182C54" stroke-width="4"/>')
        out.append(f'  <path d="{path_d}" fill="none" stroke="{bcol}" stroke-width="2.5" class="bus-flow" filter="url(#glow-cyan)"/>')

    # Render each branch column
    for btitle, bx, bcol, items in branches:
        col_x = bx - 170
        col_w = 340
        out.append(f'  <rect x="{col_x}" y="122" width="{col_w}" height="38" rx="8" fill="#0B1730" stroke="{bcol}" stroke-width="1.8"/>')
        out.append(f'  <text x="{bx}" y="146" text-anchor="middle" class="mono" font-size="13" font-weight="bold" fill="{bcol}">{btitle}</text>')

        # Vertical spine connecting child skill nodes
        out.append(f'  <line x1="{col_x + 18}" y1="160" x2="{col_x + 18}" y2="394" stroke="#1A325E" stroke-width="2.5"/>')
        out.append(f'  <line x1="{col_x + 18}" y1="160" x2="{col_x + 18}" y2="394" stroke="{bcol}" stroke-width="2" class="bus-flow"/>')

        iy = 172
        for sname, sdesc, spct in items:
            out.append(f'  <line x1="{col_x + 18}" y1="{iy + 20}" x2="{col_x + 36}" y2="{iy + 20}" stroke="{bcol}" stroke-width="1.8"/>')
            out.append(f'  <circle cx="{col_x + 18}" cy="{iy + 20}" r="4.5" fill="#050811" stroke="{bcol}" stroke-width="2"/>')
            out.append(f'  <rect x="{col_x + 36}" y="{iy}" width="{col_w - 42}" height="40" rx="7" fill="#091328" stroke="#1E3563"/>')
            out.append(f'  <text x="{col_x + 48}" y="{iy + 17}" class="sans" font-size="12.5" font-weight="700" fill="#F1F5F9">{sname}</text>')
            out.append(f'  <text x="{col_x + 48}" y="{iy + 32}" class="mono" font-size="9.5" fill="#94A3B8">{sdesc}</text>')
            # Mini mastery bar on right side of node
            bar_x = col_x + 216
            out.append(f'  <text x="{col_x + col_w - 16}" y="{iy + 16}" text-anchor="end" class="mono" font-size="10" font-weight="bold" fill="{bcol}">{spct}%</text>')
            out.append(f'  <rect x="{bar_x}" y="{iy + 23}" width="102" height="7" rx="3.5" fill="#050811" stroke="#1E3563"/>')
            bw = 102 * spct / 100.0
            out.append(f'  <rect x="{bar_x}" y="{iy + 23}" width="{bw:.1f}" height="7" rx="3.5" fill="{bcol}"/>')
            iy += 49

    out.append("</svg>")
    return "\n".join(out)


def build_competitive_svg() -> str:
    W, H = 1200, 240
    defs = """
    <linearGradient id="compBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050812"/>
      <stop offset="100%" stop-color="#0A1328"/>
    </linearGradient>
    """
    out: List[str] = [svg_header(W, H, "Competitive Coding Arena Telemetry", defs=defs)]
    out.append(f'  <rect width="{W}" height="{H}" rx="16" fill="url(#compBg)" stroke="#1E3563" stroke-width="1.5"/>')

    arenas = [
        (24, "LEETCODE ARENA", "200+ PROBLEMS SOLVED", "ALGORITHMS • BITWISE • DP • TREES", "#FFB800", 0.78, "RANK: TOP CODER"),
        (612, "SKILLRACK ARENA", "1,200+ PROBLEMS SOLVED", "C • C++ • PYTHON • DAILY CHALLENGES", "#00D9FF", 0.92, "RANK: GRANDMASTER"),
    ]
    for ax, title, metric, sub, col, ratio, rank in arenas:
        aw = 564
        out.append(f'  <rect x="{ax}" y="20" width="{aw}" height="200" rx="14" fill="#081022" stroke="{col}" stroke-opacity="0.6" stroke-width="1.5"/>')
        out.extend(hud_corner_brackets(ax, 20, aw, 200, 12, col))
        # Animated Circular Gauge
        gx, gy, gr = ax + 96, 120, 56
        circ = 2 * math.pi * gr
        dash_len = circ * ratio
        out.append(f'  <circle cx="{gx}" cy="{gy}" r="{gr}" fill="#050811" stroke="#172A4E" stroke-width="10"/>')
        out.append(
            f'  <circle cx="{gx}" cy="{gy}" r="{gr}" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round" '
            f'stroke-dasharray="{dash_len:.1f} {circ:.1f}" transform="rotate(-90 {gx} {gy})" filter="url(#glow-cyan)">'
            f'<animate attributeName="stroke-dasharray" values="0 {circ:.1f};{dash_len:.1f} {circ:.1f}" dur="1.8s" fill="freeze"/>'
            f"</circle>"
        )
        out.append(
            f'  <circle cx="{gx}" cy="{gy}" r="{gr + 12}" fill="none" stroke="{col}" stroke-width="1.2" stroke-dasharray="6 8" opacity="0.55">'
            f'<animateTransform attributeName="transform" type="rotate" from="0 {gx} {gy}" to="360 {gx} {gy}" dur="12s" repeatCount="indefinite"/></circle>'
        )
        out.append(f'  <text x="{gx}" y="{gy + 5}" text-anchor="middle" class="mono" font-size="16" font-weight="bold" fill="#F1F5F9">{int(ratio*100)}%</text>')

        # Right side text
        tx = ax + 184
        out.append(f'  <text x="{tx}" y="62" class="mono" font-size="12" font-weight="bold" fill="{col}">{title}</text>')
        out.append(f'  <text x="{tx}" y="98" class="sans" font-size="24" font-weight="900" fill="#F1F5F9">{metric}</text>')
        out.append(f'  <text x="{tx}" y="124" class="mono" font-size="10.5" fill="#94A3B8">{sub}</text>')
        out.append(f'  <rect x="{tx}" y="144" width="190" height="28" rx="6" fill="#0D1933" stroke="{col}" stroke-opacity="0.7"/>')
        out.append(f'  <text x="{tx + 95}" y="162" text-anchor="middle" class="mono" font-size="11" font-weight="bold" fill="{col}">{rank}</text>')
        # Live heartbeat bar
        out.append(f'  <circle cx="{ax + aw - 28}" cy="46" r="5" fill="#00FFA3"><animate attributeName="opacity" values="1;0.25;1" dur="1.3s" repeatCount="indefinite"/></circle>')

    out.append("</svg>")
    return "\n".join(out)


def build_footer_wave_svg() -> str:
    W, H = 1200, 180
    css = """
    @keyframes waveShift1 {
      from { transform: translateX(0px); }
      to   { transform: translateX(-240px); }
    }
    @keyframes waveShift2 {
      from { transform: translateX(-240px); }
      to   { transform: translateX(0px); }
    }
    .w1 { animation: waveShift1 5s linear infinite; }
    .w2 { animation: waveShift2 7s linear infinite; }
    """
    defs = """
    <linearGradient id="footBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#050811"/>
      <stop offset="100%" stop-color="#0A1733"/>
    </linearGradient>
    <clipPath id="footClip"><rect x="0" y="0" width="1200" height="180" rx="16"/></clipPath>
    """
    out: List[str] = [svg_header(W, H, "RF Carrier Wave Footer - Vishal Meyyappan R", css, defs)]
    out.append('  <g clip-path="url(#footClip)">')
    out.append(f'    <rect width="{W}" height="{H}" fill="url(#footBg)"/>')
    out.extend(starfield_layer(W, H, count=28, seed=509))

    # Scrolling Sine Waves
    pts1: List[str] = []
    pts2: List[str] = []
    for px in range(0, 1500, 10):
        y1 = 128 + 18 * math.sin(px * 2 * math.pi / 240.0)
        y2 = 136 + 14 * math.cos(px * 2 * math.pi / 240.0)
        pts1.append(f"{px},{y1:.1f}")
        pts2.append(f"{px},{y2:.1f}")
    pts1.extend(["1500,180", "0,180"])
    pts2.extend(["1500,180", "0,180"])

    out.append(f'    <polygon points="{" ".join(pts1)}" fill="#00D9FF" fill-opacity="0.14" stroke="#00D9FF" stroke-width="2" class="w1"/>')
    out.append(f'    <polygon points="{" ".join(pts2)}" fill="#00FFA3" fill-opacity="0.12" stroke="#00FFA3" stroke-width="1.8" class="w2"/>')

    out.append('    <text x="600" y="54" text-anchor="middle" class="sans" font-size="18" font-weight="800" fill="#F1F5F9">"THE BEST WAY TO PREDICT THE FUTURE IS TO ENGINEER IT."</text>')
    out.append('    <text x="600" y="82" text-anchor="middle" class="mono" font-size="12" fill="#00D9FF">⭐ IF YOU LIKE WHAT I BUILD — STAR A REPO. IT FUELS THE NEXT ONE. ⭐</text>')
    out.append('    <text x="600" y="160" text-anchor="middle" class="mono" font-size="10.5" fill="#94A3B8">END OF TRANSMISSION // CARRIER LOCK: 100% // VISHAL-R07</text>')
    out.append("  </g>")
    out.append("</svg>")
    return "\n".join(out)
