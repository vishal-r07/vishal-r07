"""Generators for 03-cyber-snake-arcade.svg and 04-rpg-character-sheet.svg."""

from __future__ import annotations

import math
from typing import List, Tuple
from svg_core import (
    esc,
    hex_polygon_points,
    hud_corner_brackets,
    starfield_layer,
    svg_header,
)


def _build_closed_snake_loop() -> List[Tuple[int, int]]:
    """Build a strictly 4-connected closed loop on a 26x10 grid (cols 0..25, rows 0..9)."""
    pts: List[Tuple[int, int]] = []

    def add_line(c1: int, r1: int, c2: int, r2: int) -> None:
        dc = 0 if c1 == c2 else (1 if c2 > c1 else -1)
        dr = 0 if r1 == r2 else (1 if r2 > r1 else -1)
        c, r = c1, r1
        while True:
            if not pts or pts[-1] != (c, r):
                pts.append((c, r))
            if (c, r) == (c2, r2):
                break
            c += dc
            r += dr

    # Winding arcade path across the 26x10 grid
    add_line(2, 1, 10, 1)
    add_line(10, 1, 10, 4)
    add_line(10, 4, 16, 4)
    add_line(16, 4, 16, 1)
    add_line(16, 1, 23, 1)
    add_line(23, 1, 23, 8)
    add_line(23, 8, 17, 8)
    add_line(17, 8, 17, 6)
    add_line(17, 6, 12, 6)
    add_line(12, 6, 12, 8)
    add_line(12, 8, 2, 8)
    add_line(2, 8, 2, 1)

    # Drop duplicate closing point at end so loop wraps seamlessly from pts[-1] -> pts[0]
    if pts[-1] == pts[0]:
        pts.pop()

    # Validate strict 4-connectivity
    n = len(pts)
    for i in range(n):
        c1, r1 = pts[i]
        c2, r2 = pts[(i + 1) % n]
        assert abs(c1 - c2) + abs(r1 - r2) == 1, f"Non-adjacent step at {i}: {(c1, r1)} -> {(c2, r2)}"
    return pts


def build_cyber_snake_svg() -> str:
    W, H = 1200, 380
    COLS, ROWS = 26, 10
    CELL = 24
    GAP = 3
    STEP = CELL + GAP
    GX0, GY0 = 250, 74

    loop_pts = _build_closed_snake_loop()
    N = len(loop_pts)  # 70 steps
    DUR = 14.0

    css = """
    @keyframes btnPulse {
      0%, 100% { fill-opacity: 0.75; }
      50% { fill-opacity: 1; }
    }
    @keyframes snkScore1 { 0%,14%{opacity:1} 15%,100%{opacity:0} }
    @keyframes snkScore2 { 0%,14%{opacity:0} 15%,30%{opacity:1} 31%,100%{opacity:0} }
    @keyframes snkScore3 { 0%,30%{opacity:0} 31%,48%{opacity:1} 49%,100%{opacity:0} }
    @keyframes snkScore4 { 0%,48%{opacity:0} 49%,67%{opacity:1} 68%,100%{opacity:0} }
    @keyframes snkScore5 { 0%,67%{opacity:0} 68%,84%{opacity:1} 85%,100%{opacity:0} }
    @keyframes snkScore6 { 0%,84%{opacity:0} 85%,100%{opacity:1} }
    .sc1 { animation: snkScore1 14s steps(1) infinite; }
    .sc2 { animation: snkScore2 14s steps(1) infinite; }
    .sc3 { animation: snkScore3 14s steps(1) infinite; }
    .sc4 { animation: snkScore4 14s steps(1) infinite; }
    .sc5 { animation: snkScore5 14s steps(1) infinite; }
    .sc6 { animation: snkScore6 14s steps(1) infinite; }
    """

    defs = """
    <linearGradient id="consoleBody" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0B1328"/>
      <stop offset="50%" stop-color="#111D3B"/>
      <stop offset="100%" stop-color="#070D1D"/>
    </linearGradient>
    <linearGradient id="screenBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#030712"/>
      <stop offset="100%" stop-color="#061224"/>
    </linearGradient>
    """

    out: List[str] = [svg_header(W, H, "Cyber-Snake Arcade - Contribution and Tech Eater", css, defs)]

    # Outer Handheld Arcade Console Frame
    out.append(f'  <rect width="{W}" height="{H}" rx="26" fill="url(#consoleBody)" stroke="#00D9FF" stroke-width="2" stroke-opacity="0.65"/>')
    out.append(f'  <rect x="14" y="14" width="{W - 28}" height="{H - 28}" rx="20" fill="none" stroke="#1E3563" stroke-width="1.5"/>')

    # LEFT CONSOLE DECK: D-PAD + HARDWARE BADGES
    out.append('  <g id="left-controls">')
    out.append('    <text x="122" y="54" text-anchor="middle" class="mono" font-size="12" font-weight="bold" fill="#00D9FF">STM32-ARCADE</text>')
    out.append('    <text x="122" y="72" text-anchor="middle" class="mono" font-size="10" fill="#94A3B8">SNAKE-OS v4.2</text>')
    # D-Pad base
    out.append('    <circle cx="122" cy="184" r="68" fill="#060B18" stroke="#1E3563" stroke-width="2"/>')
    out.append('    <rect x="104" y="132" width="36" height="104" rx="6" fill="#17284B" stroke="#00D9FF" stroke-opacity="0.5"/>')
    out.append('    <rect x="70" y="166" width="104" height="36" rx="6" fill="#17284B" stroke="#00D9FF" stroke-opacity="0.5"/>')
    out.append('    <circle cx="122" cy="184" r="11" fill="#0B1328" stroke="#00FFA3" stroke-width="1.5"/>')
    # D-Pad directional LEDs
    for dx, dy, lbl, beg in [(122, 146, "▲", "2.4s"), (122, 226, "▼", "0.8s"), (84, 188, "◀", "4.5s"), (160, 188, "▶", "0.0s")]:
        out.append(
            f'    <text x="{dx}" y="{dy}" text-anchor="middle" class="mono" font-size="12" fill="#00FFA3">'
            f'{lbl}<animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" begin="{beg}" repeatCount="indefinite"/></text>'
        )
    # Speaker grille
    for row in range(3):
        for col in range(5):
            out.append(f'    <circle cx="{76 + col * 22}" cy="{292 + row * 14}" r="3.2" fill="#060B18" stroke="#1E3563"/>')
    out.append("  </g>")

    # RIGHT CONSOLE DECK: SCORE + A/B BUTTONS
    out.append('  <g id="right-controls">')
    out.append('    <rect x="984" y="42" width="184" height="114" rx="10" fill="#050A17" stroke="#1E3563" stroke-width="1.5"/>')
    out.append('    <text x="1076" y="64" text-anchor="middle" class="mono" font-size="11" font-weight="bold" fill="#FFB800">ARCADE TELEMETRY</text>')
    out.append('    <text x="1000" y="90" class="mono" font-size="11" fill="#94A3B8">SCORE:</text>')
    for scls, sval in [("sc1", "00150"), ("sc2", "00350"), ("sc3", "00600"), ("sc4", "00900"), ("sc5", "01250"), ("sc6", "01650")]:
        out.append(f'    <text x="1152" y="90" text-anchor="end" class="mono {scls}" font-size="13" font-weight="bold" fill="#00FFA3">{sval}</text>')
    out.append('    <text x="1000" y="114" class="mono" font-size="11" fill="#94A3B8">LENGTH:</text>')
    out.append('    <text x="1152" y="114" text-anchor="end" class="mono" font-size="12" font-weight="bold" fill="#00D9FF">12 NODES</text>')
    out.append('    <text x="1000" y="138" class="mono" font-size="11" fill="#94A3B8">FPS:</text>')
    out.append('    <text x="1152" y="138" text-anchor="end" class="mono" font-size="12" font-weight="bold" fill="#FF2A85">60 Hz</text>')

    # A & B Neon Buttons
    out.append('    <circle cx="1118" cy="212" r="28" fill="#060B18" stroke="#FF2A85" stroke-width="2"/>')
    out.append('    <circle cx="1118" cy="212" r="21" fill="#FF2A85" fill-opacity="0.85"><animate attributeName="fill-opacity" values="0.65;1;0.65" dur="1.6s" repeatCount="indefinite"/></circle>')
    out.append('    <text x="1118" y="218" text-anchor="middle" class="sans" font-size="18" font-weight="900" fill="#FFFFFF">A</text>')

    out.append('    <circle cx="1040" cy="264" r="28" fill="#060B18" stroke="#00D9FF" stroke-width="2"/>')
    out.append('    <circle cx="1040" cy="264" r="21" fill="#00D9FF" fill-opacity="0.85"><animate attributeName="fill-opacity" values="0.65;1;0.65" dur="1.6s" begin="0.8s" repeatCount="indefinite"/></circle>')
    out.append('    <text x="1040" y="270" text-anchor="middle" class="sans" font-size="18" font-weight="900" fill="#050811">B</text>')

    out.append('    <rect x="998" y="318" width="156" height="24" rx="12" fill="#060B18" stroke="#00FFA3" stroke-opacity="0.5"/>')
    out.append('    <text x="1076" y="334" text-anchor="middle" class="mono" font-size="10" fill="#00FFA3">LIVE CONTRIB EATER</text>')
    out.append("  </g>")

    # CENTER SCREEN BEZEL
    out.append('  <rect x="230" y="28" width="738" height="328" rx="14" fill="url(#screenBg)" stroke="#00D9FF" stroke-width="2"/>')
    out.extend(hud_corner_brackets(230, 28, 738, 328, 14, "#00FFA3"))
    out.append('  <text x="250" y="54" class="mono" font-size="12" font-weight="bold" fill="#00D9FF">⚡ CYBER-SNAKE // HARDWARE SKILL HARVESTER</text>')
    out.append('  <text x="948" y="54" text-anchor="end" class="mono" font-size="11" fill="#00FFA3">GRID: 26x10 | MODE: AUTO-AI</text>')

    # Contribution Grid Cells (26x10)
    contrib_shades = ["#0D1B2E", "#0E2942", "#0F3D4C", "#0D5C54", "#0C7B5B"]
    out.append('  <g id="contrib-grid">')
    for r in range(ROWS):
        for c in range(COLS):
            cx = GX0 + c * STEP
            cy = GY0 + r * STEP
            shade_idx = (c * 3 + r * 5) % len(contrib_shades)
            col = contrib_shades[shade_idx]
            out.append(f'    <rect x="{cx}" y="{cy}" width="{CELL}" height="{CELL}" rx="4" fill="{col}" stroke="#091322" stroke-width="1"/>')
    out.append("  </g>")

    # Food Orbs placed along the loop
    foods = [
        (10, "#FFB800", "C++"),
        (22, "#FF2A85", "RTL"),
        (34, "#00D9FF", "AI"),
        (46, "#FFB800", "RF"),
        (56, "#FF6B35", "PCB"),
        (65, "#FF2A85", "MCU"),
    ]
    out.append('  <g id="food-orbs">')
    for step_idx, fcol, flbl in foods:
        fc, fr = loop_pts[step_idx]
        fx = GX0 + fc * STEP + CELL / 2.0
        fy = GY0 + fr * STEP + CELL / 2.0
        kt = step_idx / float(N)
        kt_before = max(0.0, kt - 0.015)
        kt_after = min(1.0, kt + 0.04)
        kt_respawn = min(1.0, kt + 0.28)

        out.append('    <g>')
        out.append(f'      <circle cx="{fx:.1f}" cy="{fy:.1f}" r="9.5" fill="{fcol}" filter="url(#glow-cyan)"/>')
        out.append(f'      <text x="{fx:.1f}" y="{fy + 3.2:.1f}" text-anchor="middle" class="mono" font-size="8" font-weight="bold" fill="#050811">{flbl}</text>')
        if kt_respawn < 0.99:
            out.append(
                f'      <animate attributeName="opacity" values="1;1;0;0;1;1" '
                f'keyTimes="0;{kt_before:.3f};{kt:.3f};{kt_respawn:.3f};{min(0.99, kt_respawn + 0.02):.3f};1" '
                f'dur="{DUR}s" repeatCount="indefinite"/>'
            )
        else:
            out.append(
                f'      <animate attributeName="opacity" values="1;1;0;0" '
                f'keyTimes="0;{kt_before:.3f};{kt:.3f};1" dur="{DUR}s" repeatCount="indefinite"/>'
            )
        out.append("    </g>")
        # Burst Ring when eaten
        out.append(f'    <circle cx="{fx:.1f}" cy="{fy:.1f}" r="6" fill="none" stroke="{fcol}" stroke-width="2" opacity="0">')
        out.append(
            f'      <animate attributeName="r" values="6;6;22;22" '
            f'keyTimes="0;{kt:.3f};{kt_after:.3f};1" dur="{DUR}s" repeatCount="indefinite"/>'
        )
        out.append(
            f'      <animate attributeName="opacity" values="0;0;1;0;0" '
            f'keyTimes="0;{kt_before:.3f};{kt:.3f};{kt_after:.3f};1" dur="{DUR}s" repeatCount="indefinite"/>'
        )
        out.append("    </circle>")
    out.append("  </g>")

    # 12-Segment Glowing Snake following loop_pts smoothly
    SNAKE_LEN = 12
    kt_list = [f"{i / float(N):.4f}" for i in range(N + 1)]
    kt_str = ";".join(kt_list)

    seg_colors = [
        "#00FFA3",  # Head
        "#00F5B8",
        "#00EACC",
        "#00DFDF",
        "#00D4F0",
        "#00C5FF",
        "#12B0FF",
        "#3898FF",
        "#5E80FF",
        "#7D66F5",
        "#9253EB",
        "#9D4EDD",  # Tail
    ]

    out.append('  <g id="cyber-snake">')
    # Draw tail first so head sits cleanly on top
    for seg in range(SNAKE_LEN - 1, -1, -1):
        pad = 1.5 if seg == 0 else (2.5 + seg * 0.35)
        sz = CELL - 2 * pad
        rx_vals: List[str] = []
        ry_vals: List[str] = []
        for k in range(N + 1):
            c, r = loop_pts[(k - seg) % N]
            rx_vals.append(f"{GX0 + c * STEP + pad:.1f}")
            ry_vals.append(f"{GY0 + r * STEP + pad:.1f}")
        col = seg_colors[seg]
        filt = ' filter="url(#glow-cyan)"' if seg < 3 else ""
        rad = 6 if seg == 0 else 4.5
        out.append(f'    <rect width="{sz:.1f}" height="{sz:.1f}" rx="{rad}" fill="{col}"{filt}>')
        out.append(f'      <animate attributeName="x" values="{";".join(rx_vals)}" keyTimes="{kt_str}" dur="{DUR}s" repeatCount="indefinite"/>')
        out.append(f'      <animate attributeName="y" values="{";".join(ry_vals)}" keyTimes="{kt_str}" dur="{DUR}s" repeatCount="indefinite"/>')
        out.append("    </rect>")

    # Head visor eyes tracking head (seg=0)
    eye_x_vals = [f"{GX0 + loop_pts[k % N][0] * STEP + 6:.1f}" for k in range(N + 1)]
    eye_y_vals = [f"{GY0 + loop_pts[k % N][1] * STEP + 7:.1f}" for k in range(N + 1)]
    out.append('    <g>')
    out.append('      <rect width="12" height="5" rx="2" fill="#050811"/>')
    out.append(f'      <animateTransform attributeName="transform" type="translate" values="{";".join(f"{x},{y}" for x, y in zip(eye_x_vals, eye_y_vals))}" keyTimes="{kt_str}" dur="{DUR}s" repeatCount="indefinite"/>')
    out.append("    </g>")
    out.append("  </g>")

    out.append('  <rect x="230" y="28" width="738" height="328" rx="14" fill="url(#scanlines)" opacity="0.28"/>')
    out.append("</svg>")
    return "\n".join(out)


def build_rpg_sheet_svg() -> str:
    W, H = 1200, 450
    css = """
    @keyframes lineScan {
      0%   { transform: translateY(0px); }
      50%  { transform: translateY(236px); }
      100% { transform: translateY(0px); }
    }
    @keyframes blinkCur {
      0%, 49% { opacity: 1; }
      50%, 100% { opacity: 0; }
    }
    @keyframes statPulse {
      0%, 100% { fill-opacity: 0.24; }
      50%      { fill-opacity: 0.42; }
    }
    .line-scan { animation: lineScan 7s ease-in-out infinite; }
    .blink-cur { animation: blinkCur 1s step-end infinite; }
    .stat-poly { animation: statPulse 3s ease-in-out infinite; }
    """

    defs = """
    <linearGradient id="rpgBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050914"/>
      <stop offset="100%" stop-color="#0B142B"/>
    </linearGradient>
    <linearGradient id="xpGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#00D9FF"/>
      <stop offset="50%" stop-color="#00FFA3"/>
      <stop offset="100%" stop-color="#FFB800"/>
    </linearGradient>
    """

    out: List[str] = [svg_header(W, H, "RPG Player Character Sheet and Debugger Profile", css, defs)]
    out.append(f'  <rect width="{W}" height="{H}" rx="18" fill="url(#rpgBg)" stroke="#1E3563" stroke-width="1.5"/>')
    out.extend(starfield_layer(W, H, count=36, seed=211))

    # LEFT PANEL: RPG CHARACTER SHEET & HEXAGON STATS
    out.append('  <g id="rpg-left">')
    out.append('    <rect x="22" y="20" width="568" height="410" rx="14" fill="#081022" stroke="#00D9FF" stroke-opacity="0.55" stroke-width="1.5"/>')
    out.extend(hud_corner_brackets(22, 20, 568, 410, 14, "#00D9FF"))

    # Player Header
    out.append('    <circle cx="76" cy="72" r="30" fill="#0E1E3C" stroke="#00FFA3" stroke-width="2"/>')
    out.append('    <circle cx="76" cy="72" r="35" fill="none" stroke="#00D9FF" stroke-width="1.5" stroke-dasharray="10 6"><animateTransform attributeName="transform" type="rotate" from="0 76 72" to="360 76 72" dur="9s" repeatCount="indefinite"/></circle>')
    # Mini chip icon inside avatar circle
    out.append('    <rect x="64" y="60" width="24" height="24" rx="4" fill="#00D9FF" fill-opacity="0.2" stroke="#00D9FF" stroke-width="1.8"/>')
    out.append('    <text x="76" y="76" text-anchor="middle" class="mono" font-size="11" font-weight="bold" fill="#00FFA3">AI</text>')

    out.append('    <text x="122" y="60" class="sans" font-size="20" font-weight="800" fill="#F1F5F9">CLASS: SILICON MAGE</text>')
    out.append('    <text x="122" y="80" class="mono" font-size="11.5" fill="#00D9FF">GUILD: CHENNAI INSTITUTE OF TECHNOLOGY (ECE)</text>')
    out.append('    <rect x="466" y="46" width="104" height="28" rx="6" fill="#17284B" stroke="#FFB800"/>')
    out.append('    <text x="518" y="64" text-anchor="middle" class="mono" font-size="12" font-weight="bold" fill="#FFB800">LVL 21</text>')

    # XP Bar
    out.append('    <text x="42" y="122" class="mono" font-size="10.5" fill="#94A3B8">XP PROGRESS TO LVL 22 [9,450 / 10,000]</text>')
    out.append('    <rect x="42" y="130" width="526" height="12" rx="6" fill="#0D1830" stroke="#1E3563"/>')
    out.append('    <rect x="42" y="130" width="496" height="12" rx="6" fill="url(#xpGrad)"><animate attributeName="width" values="0;496" dur="1.6s" fill="freeze"/></rect>')

    # Hexagon Radar Chart (Center: 200, 272, MaxR: 88)
    hcx, hcy, max_r = 200.0, 272.0, 86.0
    for frac in (1.0, 0.75, 0.5, 0.25):
        pts = hex_polygon_points(hcx, hcy, [max_r * frac] * 6)
        out.append(f'    <polygon points="{pts}" fill="none" stroke="#1C3664" stroke-width="1.2"/>')

    # Axis lines + labels
    stat_items = [
        ("EMBEDDED", 96, "#00D9FF"),
        ("AI / CV", 91, "#00FFA3"),
        ("FPGA / RTL", 88, "#9D4EDD"),
        ("RF / RADAR", 90, "#FFB800"),
        ("ALGORITHMS", 89, "#FF6B35"),
        ("HACKATHONS", 98, "#FF2A85"),
    ]
    for i, (slbl, sval, scol) in enumerate(stat_items):
        ang = math.radians(-90 + i * 60)
        ax = hcx + max_r * math.cos(ang)
        ay = hcy + max_r * math.sin(ang)
        out.append(f'    <line x1="{hcx}" y1="{hcy}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#1C3664" stroke-width="1"/>')
        lx = hcx + (max_r + 24) * math.cos(ang)
        ly = hcy + (max_r + 18) * math.sin(ang) + 4
        anchor = "middle"
        if math.cos(ang) > 0.3:
            anchor = "start"
            lx -= 10
        elif math.cos(ang) < -0.3:
            anchor = "end"
            lx += 10
        out.append(f'    <text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" class="mono" font-size="9.5" font-weight="bold" fill="{scol}">{slbl} {sval}</text>')

    data_radii = [max_r * (v / 100.0) for _, v, _ in stat_items]
    data_pts = hex_polygon_points(hcx, hcy, data_radii)
    out.append(f'    <polygon points="{data_pts}" fill="#00D9FF" class="stat-poly" stroke="#00FFA3" stroke-width="2" filter="url(#glow-cyan)"/>')
    for i, (slbl, sval, scol) in enumerate(stat_items):
        ang = math.radians(-90 + i * 60)
        px = hcx + data_radii[i] * math.cos(ang)
        py = hcy + data_radii[i] * math.sin(ang)
        out.append(f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="{scol}" stroke="#050811" stroke-width="1.2"/>')

    # Equipped Gear Inventory (Right column inside Left Panel)
    out.append('    <text x="366" y="178" class="mono" font-size="11" font-weight="bold" fill="#FFB800">EQUIPPED LOADOUT</text>')
    gear = [
        ("ESP32-S3", "WiFi/BLE MCU", "#FF3B5C"),
        ("STM32H7", "Real-Time DSP", "#00D9FF"),
        ("XILINX FPGA", "Verilog RTL", "#9D4EDD"),
        ("JETSON NANO", "Edge CV / AI", "#00FFA3"),
        ("ALTIUM PCB", "4-Layer RF", "#FFB800"),
    ]
    gy = 192
    for gname, gdesc, gcol in gear:
        out.append(f'    <rect x="366" y="{gy}" width="202" height="38" rx="6" fill="#0C1933" stroke="{gcol}" stroke-opacity="0.55"/>')
        out.append(f'    <rect x="374" y="{gy + 8}" width="6" height="22" rx="3" fill="{gcol}"/>')
        out.append(f'    <text x="390" y="{gy + 17}" class="mono" font-size="11" font-weight="bold" fill="#F1F5F9">{gname}</text>')
        out.append(f'    <text x="390" y="{gy + 31}" class="mono" font-size="9.5" fill="#94A3B8">{gdesc}</text>')
        gy += 44
    out.append("  </g>")

    # RIGHT PANEL: LIVE PYTHON DEBUGGER + LANGUAGES
    out.append('  <g id="rpg-right">')
    out.append('    <rect x="610" y="20" width="568" height="410" rx="14" fill="#060D1D" stroke="#00FFA3" stroke-opacity="0.55" stroke-width="1.5"/>')
    out.extend(hud_corner_brackets(610, 20, 568, 410, 14, "#FFB800"))

    # IDE Window Top Bar
    out.append('    <rect x="610" y="20" width="568" height="34" rx="14" fill="#0D1A35"/>')
    out.append('    <circle cx="634" cy="37" r="5.5" fill="#FF3B5C"/>')
    out.append('    <circle cx="654" cy="37" r="5.5" fill="#FFB800"/>')
    out.append('    <circle cx="674" cy="37" r="5.5" fill="#00FFA3"/>')
    out.append('    <text x="700" y="41" class="mono" font-size="11.5" fill="#94A3B8">vishal_profile.py — [DEBUGGING REGISTER 0x07]</text>')

    # Moving active-line highlight bar
    out.append('    <rect x="622" y="64" width="544" height="20" rx="3" fill="#00D9FF" fill-opacity="0.10" class="line-scan"/>')

    code_lines = [
        ("01", "#9D4EDD", "class ", "#00FFA3", "VishalMeyyappanR:"),
        ("02", "#94A3B8", "    role       = ", "#FFB800", '"Embedded Systems + AI Engineer"'),
        ("03", "#94A3B8", "    college    = ", "#FFB800", '"Chennai Institute of Technology"'),
        ("04", "#94A3B8", "    degree     = ", "#FFB800", '"B.E. ECE — Advanced Comm Tech"'),
        ("05", "#94A3B8", "    superpowers = [", "#00D9FF", ""),
        ("06", "#94A3B8", "        ", "#00FFA3", '"Making hardware talk to each other",'),
        ("07", "#94A3B8", "        ", "#00FFA3", '"Teaching machines to see Sign Language",'),
        ("08", "#94A3B8", "        ", "#00FFA3", '"Winning national hackathons (x3)",'),
        ("09", "#94A3B8", "        ", "#00FFA3", '"Building radars from scratch (literally)"'),
        ("10", "#94A3B8", "    ]", "#00D9FF", ""),
        ("11", "#94A3B8", "    mission    = ", "#FF2A85", '"Building the future, 1 register at a time"'),
    ]
    cy = 78
    for lno, c1, t1, c2, t2 in code_lines:
        out.append(f'    <text x="630" y="{cy}" class="mono" font-size="11" fill="#475569">{lno}</text>')
        out.append(f'    <text x="654" y="{cy}" class="mono" font-size="11.5"><tspan fill="{c1}">{esc(t1)}</tspan><tspan fill="{c2}">{esc(t2)}</tspan></text>')
        cy += 22
    out.append('    <rect x="1084" y="286" width="8" height="14" fill="#00FFA3" class="blink-cur"/>')

    # Language Proficiency Bars
    out.append('    <rect x="626" y="324" width="536" height="90" rx="8" fill="#0A1429" stroke="#1E3563"/>')
    out.append('    <text x="642" y="344" class="mono" font-size="11" font-weight="bold" fill="#00D9FF">HUMAN &amp; PROTOCOL LANGUAGES</text>')
    langs = [
        ("TAMIL (NATIVE)", 100, "#00FFA3", 642),
        ("ENGLISH (FLUENT)", 98, "#00D9FF", 818),
        ("MANDARIN (TOCFL N2)", 82, "#FFB800", 994),
    ]
    for llbl, lpct, lcol, lx in langs:
        out.append(f'    <text x="{lx}" y="368" class="mono" font-size="10" font-weight="bold" fill="#F1F5F9">{llbl}</text>')
        out.append(f'    <rect x="{lx}" y="376" width="150" height="10" rx="5" fill="#050811" stroke="#1E3563"/>')
        lw = 150 * lpct / 100.0
        out.append(f'    <rect x="{lx}" y="376" width="{lw:.1f}" height="10" rx="5" fill="{lcol}"><animate attributeName="width" values="0;{lw:.1f}" dur="1.5s" fill="freeze"/></rect>')
        out.append(f'    <text x="{lx}" y="401" class="mono" font-size="9.5" fill="{lcol}">SYNC: {lpct}%</text>')
    out.append("  </g>")
    out.append("</svg>")
    return "\n".join(out)
