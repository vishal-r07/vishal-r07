"""Generators for 01-cyber-hero-command.svg and 02-mario-hardware-quest.svg."""

from __future__ import annotations

import math
from typing import List
from svg_core import (
    PALETTE,
    esc,
    hex_polygon_points,
    hud_corner_brackets,
    render_pixel_sprite,
    starfield_layer,
    svg_header,
)


def build_hero_command_svg() -> str:
    W, H = 1200, 440
    css = """
    @keyframes dashFlow {
      from { stroke-dashoffset: 240; }
      to   { stroke-dashoffset: 0; }
    }
    @keyframes dashReverse {
      from { stroke-dashoffset: 0; }
      to   { stroke-dashoffset: 240; }
    }
    @keyframes scanBeam {
      0%   { transform: translateY(0px); opacity: 0.0; }
      10%  { opacity: 0.75; }
      90%  { opacity: 0.75; }
      100% { transform: translateY(380px); opacity: 0.0; }
    }
    @keyframes role1 {
      0%, 22% { opacity: 1; }
      25%, 100% { opacity: 0; }
    }
    @keyframes role2 {
      0%, 24% { opacity: 0; }
      25%, 47% { opacity: 1; }
      50%, 100% { opacity: 0; }
    }
    @keyframes role3 {
      0%, 49% { opacity: 0; }
      50%, 72% { opacity: 1; }
      75%, 100% { opacity: 0; }
    }
    @keyframes role4 {
      0%, 74% { opacity: 0; }
      75%, 97% { opacity: 1; }
      100% { opacity: 0; }
    }
    @keyframes blink {
      0%, 49% { opacity: 1; }
      50%, 100% { opacity: 0; }
    }
    @keyframes pulseSoft {
      0%, 100% { opacity: 0.55; }
      50% { opacity: 1; }
    }
    @keyframes waveScroll {
      from { transform: translateX(0px); }
      to   { transform: translateX(-120px); }
    }
    .trace-flow { stroke-dasharray: 18 102; animation: dashFlow 2.6s linear infinite; }
    .trace-flow-slow { stroke-dasharray: 14 106; animation: dashReverse 3.8s linear infinite; }
    .scan-beam { animation: scanBeam 5.5s linear infinite; }
    .role-1 { animation: role1 12s infinite; }
    .role-2 { animation: role2 12s infinite; }
    .role-3 { animation: role3 12s infinite; }
    .role-4 { animation: role4 12s infinite; }
    .cursor-blink { animation: blink 1s step-end infinite; }
    .wave-scroll { animation: waveScroll 2.2s linear infinite; }
    """

    defs = """
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#040711"/>
      <stop offset="50%" stop-color="#091227"/>
      <stop offset="100%" stop-color="#050915"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#00D9FF"/>
      <stop offset="50%" stop-color="#00FFA3"/>
      <stop offset="100%" stop-color="#FFB800"/>
    </linearGradient>
    <linearGradient id="radarSweep" x1="0.5" y1="0.5" x2="1" y2="0.1">
      <stop offset="0%" stop-color="#00FFA3" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#00D9FF" stop-opacity="0.0"/>
    </linearGradient>
    <linearGradient id="beamGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#00D9FF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00D9FF" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#00D9FF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="scopeClip">
      <rect x="368" y="256" width="464" height="92" rx="8"/>
    </clipPath>
    <clipPath id="heroClip">
      <rect x="14" y="14" width="1172" height="412" rx="14"/>
    </clipPath>
    """

    out: List[str] = [svg_header(W, H, "Vishal Meyyappan R - Embedded Systems and AI Command Bridge", css, defs)]

    # Base frame
    out.append(f'  <rect width="{W}" height="{H}" rx="18" fill="url(#bgGrad)"/>')
    out.append('  <rect x="14" y="14" width="1172" height="412" rx="14" fill="url(#grid-dots)" stroke="#1E3563" stroke-width="1.5"/>')

    # Starfield
    out.extend(starfield_layer(W, H, count=48, seed=107))

    # PCB copper traces in background
    pcb_paths = [
        ("M 24 72 L 160 72 L 195 108 L 320 108", "#00D9FF", "trace-flow"),
        ("M 24 378 L 190 378 L 226 342 L 348 342", "#00FFA3", "trace-flow-slow"),
        ("M 860 102 L 990 102 L 1030 64 L 1176 64", "#FFB800", "trace-flow"),
        ("M 848 348 L 975 348 L 1018 386 L 1176 386", "#9D4EDD", "trace-flow-slow"),
        ("M 355 48 L 430 48 L 452 70 L 748 70 L 770 48 L 845 48", "#00D9FF", "trace-flow"),
        ("M 355 398 L 455 398 L 478 376 L 722 376 L 745 398 L 845 398", "#00FFA3", "trace-flow-slow"),
    ]
    out.append('  <g id="pcb-bus" opacity="0.85">')
    for path_d, col, cls in pcb_paths:
        out.append(f'    <path d="{path_d}" fill="none" stroke="#15284B" stroke-width="3" stroke-linecap="round"/>')
        out.append(f'    <path d="{path_d}" fill="none" stroke="{col}" stroke-width="2.2" class="{cls}" filter="url(#glow-cyan)"/>')
    # PCB via pads
    vias = [(160, 72), (320, 108), (190, 378), (348, 342), (990, 102), (848, 348), (452, 70), (748, 70)]
    for vx, vy in vias:
        out.append(f'    <circle cx="{vx}" cy="{vy}" r="4.5" fill="#050811" stroke="#00D9FF" stroke-width="1.8"/>')
    out.append("  </g>")

    # Top status bar
    out.append('  <g id="top-bar">')
    out.append('    <rect x="34" y="26" width="1132" height="30" rx="6" fill="#091328" stroke="#1E3563" stroke-width="1"/>')
    out.append('    <circle cx="52" cy="41" r="5" fill="#00FFA3"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></circle>')
    out.append('    <text x="66" y="45" class="mono" font-size="11.5" fill="#00FFA3" font-weight="bold">SYS://VISHAL_OS v2.6 [ONLINE]</text>')
    out.append('    <text x="410" y="45" class="mono" font-size="11.5" fill="#94A3B8">NODE: CHENNAI_INST_TECH // ECE_ADV_COMM</text>')
    out.append('    <text x="900" y="45" class="mono" font-size="11.5" fill="#00D9FF">CLK: 480MHz | TX/RX: LOCKED</text>')
    out.append("  </g>")

    # LEFT MODULE: Phased-Array Radar Scope
    rcx, rcy = 185, 224
    out.append('  <g id="radar-module">')
    out.append('    <rect x="34" y="76" width="302" height="320" rx="12" fill="#081022" stroke="#1E3563" stroke-width="1.5"/>')
    out.extend(hud_corner_brackets(34, 76, 302, 320, 14, "#00D9FF"))
    out.append('    <text x="50" y="99" class="mono" font-size="11" fill="#00D9FF" font-weight="bold">RADAR // PHASED-ARRAY SCOPE</text>')
    out.append('    <text x="275" y="99" class="mono" font-size="10" fill="#00FFA3">ACTIVE</text>')

    # Concentric range rings
    for rr in (106, 80, 54, 28):
        out.append(f'    <circle cx="{rcx}" cy="{rcy}" r="{rr}" fill="none" stroke="#163558" stroke-width="1.2" stroke-dasharray="4 3"/>')
    out.append(f'    <circle cx="{rcx}" cy="{rcy}" r="110" fill="#040B18" fill-opacity="0.45" stroke="#00D9FF" stroke-width="1.5" stroke-opacity="0.6"/>')
    # Crosshairs
    out.append(f'    <line x1="{rcx - 110}" y1="{rcy}" x2="{rcx + 110}" y2="{rcy}" stroke="#163558" stroke-width="1"/>')
    out.append(f'    <line x1="{rcx}" y1="{rcy - 110}" x2="{rcx}" y2="{rcy + 110}" stroke="#163558" stroke-width="1"/>')
    out.append(f'    <line x1="{rcx - 78}" y1="{rcy - 78}" x2="{rcx + 78}" y2="{rcy + 78}" stroke="#122645" stroke-width="1"/>')
    out.append(f'    <line x1="{rcx - 78}" y1="{rcy + 78}" x2="{rcx + 78}" y2="{rcy - 78}" stroke="#122645" stroke-width="1"/>')

    # Rotating radar wedge + sweep line
    wedge_x = rcx + 108 * math.cos(math.radians(-35))
    wedge_y = rcy + 108 * math.sin(math.radians(-35))
    out.append('    <g>')
    out.append(
        f'      <path d="M {rcx} {rcy} L {rcx + 108} {rcy} A 108 108 0 0 0 {wedge_x:.1f} {wedge_y:.1f} Z" '
        f'fill="url(#radarSweep)"/>'
    )
    out.append(f'      <line x1="{rcx}" y1="{rcy}" x2="{rcx + 108}" y2="{rcy}" stroke="#00FFA3" stroke-width="2" filter="url(#glow-cyan)"/>')
    out.append(f'      <animateTransform attributeName="transform" type="rotate" from="0 {rcx} {rcy}" to="360 {rcx} {rcy}" dur="4s" repeatCount="indefinite"/>')
    out.append("    </g>")

    # Target blips
    blips = [
        (rcx + 48, rcy - 44, "#00FFA3", "0.4s", "TGT-01"),
        (rcx - 62, rcy - 30, "#FFB800", "2.1s", "RF-TX"),
        (rcx + 68, rcy + 36, "#00D9FF", "0.9s", "FPGA"),
        (rcx - 36, rcy + 68, "#FF2A85", "3.0s", "AI-CV"),
        (rcx + 16, rcy - 82, "#00FFA3", "3.5s", "SAT"),
    ]
    for bx, by, bcol, bbegin, blabel in blips:
        out.append(
            f'    <circle cx="{bx}" cy="{by}" r="3.8" fill="{bcol}" filter="url(#glow-cyan)">'
            f'<animate attributeName="opacity" values="0.2;1;0.2" dur="4s" begin="{bbegin}" repeatCount="indefinite"/></circle>'
        )
        out.append(
            f'    <circle cx="{bx}" cy="{by}" r="4" fill="none" stroke="{bcol}" stroke-width="1.2">'
            f'<animate attributeName="r" values="4;14" dur="2s" begin="{bbegin}" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.9;0" dur="2s" begin="{bbegin}" repeatCount="indefinite"/></circle>'
        )
        out.append(f'    <text x="{bx + 7}" y="{by + 3}" class="mono" font-size="8.5" fill="{bcol}" opacity="0.85">{blabel}</text>')

    out.append(f'    <circle cx="{rcx}" cy="{rcy}" r="4.5" fill="#00D9FF"/>')
    out.append('    <text x="50" y="362" class="mono" font-size="10.5" fill="#94A3B8">FREQ: 24.125 GHz FMCW</text>')
    out.append('    <text x="50" y="379" class="mono" font-size="10.5" fill="#00FFA3">RANGE: 0.2m - 120.0m | LOCK: OK</text>')
    out.append("  </g>")

    # CENTER MODULE: Hero Identity + Cycling Role + Live Oscilloscope
    out.append('  <g id="center-command">')
    out.append('    <rect x="352" y="76" width="496" height="320" rx="12" fill="#081022" stroke="#00D9FF" stroke-opacity="0.55" stroke-width="1.5"/>')
    out.extend(hud_corner_brackets(352, 76, 496, 320, 16, "#00FFA3"))

    # Pill tag
    out.append('    <rect x="448" y="92" width="304" height="24" rx="12" fill="#0E1D3A" stroke="#00D9FF" stroke-opacity="0.5"/>')
    out.append('    <text x="600" y="108" text-anchor="middle" class="mono" font-size="11" fill="#00D9FF" font-weight="bold">⚡ HARDWARE + AI ARCHITECT // LVL 21</text>')

    # Main Name with glowing shadow + crisp foreground
    out.append('    <text x="600" y="156" text-anchor="middle" class="sans" font-size="37" font-weight="900" letter-spacing="1.5" fill="#00D9FF" opacity="0.25" filter="url(#glow-strong)">VISHAL MEYYAPPAN R</text>')
    out.append('    <text x="600" y="156" text-anchor="middle" class="sans" font-size="37" font-weight="900" letter-spacing="1.5" fill="url(#titleGrad)">VISHAL MEYYAPPAN R</text>')

    # Animated Role Ticker Box
    out.append('    <rect x="372" y="174" width="456" height="38" rx="8" fill="#050A17" stroke="#1E3563"/>')
    roles = [
        ("role-1", "🔧 EMBEDDED SYSTEMS &amp; FIRMWARE ENGINEER", "#00D9FF"),
        ("role-2", "⚡ HARDWARE + EDGE AI = PURE MAGIC", "#00FFA3"),
        ("role-3", "📡 BUILDING RADARS &amp; FPGAs FROM SCRATCH", "#FFB800"),
        ("role-4", "🏆 3x NATIONAL HACKATHON CHAMPION", "#FF2A85"),
    ]
    for rcls, rtxt, rcol in roles:
        out.append(f'    <text x="600" y="198" text-anchor="middle" class="mono {rcls}" font-size="14" font-weight="bold" fill="{rcol}">{rtxt}</text>')

    # Quick stat badges row
    badges = [
        (372, 222, 106, "3x WINNER", "#FFB800"),
        (488, 222, 108, "SIH'25 FINAL", "#00FFA3"),
        (606, 222, 106, "MANDARIN N2", "#FF2A85"),
        (722, 222, 106, "1400+ SOLVED", "#00D9FF"),
    ]
    for bx, by, bw, blbl, bcol in badges:
        out.append(f'    <rect x="{bx}" y="{by}" width="{bw}" height="24" rx="5" fill="#0D1933" stroke="{bcol}" stroke-opacity="0.7"/>')
        out.append(f'    <text x="{bx + bw/2:.1f}" y="{by + 16}" text-anchor="middle" class="mono" font-size="10.5" font-weight="bold" fill="{bcol}">{blbl}</text>')

    # Live 3-Channel Oscilloscope
    out.append('    <rect x="368" y="256" width="464" height="92" rx="8" fill="#040812" stroke="#1E3563"/>')
    # Scope grid lines
    for gx in range(398, 830, 32):
        out.append(f'    <line x1="{gx}" y1="256" x2="{gx}" y2="348" stroke="#0E203D" stroke-width="1"/>')
    for gy in (279, 302, 325):
        out.append(f'    <line x1="368" y1="{gy}" x2="832" y2="{gy}" stroke="#0E203D" stroke-width="1"/>')

    # Scrolling Sine Wave + Digital PWM Square Wave
    sine_pts = []
    for px in range(368, 960, 4):
        yval = 302 + 22 * math.sin((px - 368) * math.pi / 60.0)
        sine_pts.append(f"{px},{yval:.1f}")
    pwm_path_parts = ["M 368 332"]
    for step in range(0, 600, 30):
        x0 = 368 + step
        pwm_path_parts.append(f"L {x0} 332 L {x0} 274 L {x0 + 16} 274 L {x0 + 16} 332 L {x0 + 30} 332")
    pwm_d = " ".join(pwm_path_parts)

    out.append('    <g clip-path="url(#scopeClip)">')
    out.append('      <g class="wave-scroll">')
    out.append(f'        <polyline points="{" ".join(sine_pts)}" fill="none" stroke="#00D9FF" stroke-width="2.2" filter="url(#glow-cyan)"/>')
    out.append(f'        <path d="{pwm_d}" fill="none" stroke="#00FFA3" stroke-width="1.6" opacity="0.85"/>')
    out.append("      </g>")
    out.append("    </g>")
    out.append('    <text x="378" y="270" class="mono" font-size="9.5" fill="#00D9FF">CH1: RF_CARRIER (2.4GHz)</text>')
    out.append('    <text x="695" y="270" class="mono" font-size="9.5" fill="#00FFA3">CH2: SPI_PWM [50%]</text>')

    # Command prompt line
    out.append('    <text x="372" y="376" class="mono" font-size="12" fill="#94A3B8">$ ./deploy --target=future --mode=hardware+ai</text>')
    out.append('    <rect x="706" y="365" width="8" height="14" fill="#00FFA3" class="cursor-blink"/>')
    out.append("  </g>")

    # RIGHT MODULE: Hardware Telemetry & Register Bank
    out.append('  <g id="telemetry-panel">')
    out.append('    <rect x="864" y="76" width="302" height="320" rx="12" fill="#081022" stroke="#1E3563" stroke-width="1.5"/>')
    out.extend(hud_corner_brackets(864, 76, 302, 320, 14, "#FFB800"))
    out.append('    <text x="880" y="99" class="mono" font-size="11" fill="#FFB800" font-weight="bold">MCU // CORE TELEMETRY</text>')
    out.append('    <text x="1102" y="99" class="mono" font-size="10" fill="#00D9FF">0xFF07</text>')

    specs = [
        ("MCU_MAIN", "STM32H7 / ESP32-S3", "#00D9FF", 95),
        ("RTL_FPGA", "VERILOG / SYSVERILOG", "#9D4EDD", 88),
        ("EDGE_AI", "JETSON NANO / CV", "#00FFA3", 92),
        ("PCB_CAD", "ALTIUM / PROTEUS", "#FFB800", 90),
        ("RF_SIM", "CST STUDIO / RADAR", "#FF6B35", 89),
    ]
    sy = 124
    for label, val, col, pct in specs:
        out.append(f'    <text x="882" y="{sy}" class="mono" font-size="10.5" fill="#94A3B8">{label}</text>')
        out.append(f'    <text x="1148" y="{sy}" text-anchor="end" class="mono" font-size="10.5" font-weight="bold" fill="{col}">{val}</text>')
        out.append(f'    <rect x="882" y="{sy + 7}" width="266" height="7" rx="3.5" fill="#0E1C36"/>')
        bw = 266 * pct / 100.0
        out.append(
            f'    <rect x="882" y="{sy + 7}" width="{bw:.1f}" height="7" rx="3.5" fill="{col}">'
            f'<animate attributeName="width" values="0;{bw:.1f}" dur="1.4s" fill="freeze"/>'
            f"</rect>"
        )
        sy += 43

    # Register bit indicators
    out.append('    <rect x="882" y="338" width="266" height="44" rx="6" fill="#050A17" stroke="#1E3563"/>')
    out.append('    <text x="892" y="355" class="mono" font-size="9.5" fill="#94A3B8">GPIO_PORTA [LED MATRIX]</text>')
    for i in range(12):
        lx = 894 + i * 21
        lcol = "#00FFA3" if i % 2 == 0 else "#00D9FF"
        dur = 0.7 + (i % 5) * 0.35
        out.append(
            f'    <rect x="{lx}" y="363" width="14" height="10" rx="2" fill="{lcol}">'
            f'<animate attributeName="opacity" values="0.2;1;0.2" dur="{dur:.2f}s" begin="{i*0.12:.2f}s" repeatCount="indefinite"/></rect>'
        )
    out.append("  </g>")

    # Sweeping vertical scan beam across frame
    out.append('  <g clip-path="url(#heroClip)">')
    out.append('    <rect x="14" y="14" width="1172" height="36" fill="url(#beamGrad)" class="scan-beam"/>')
    out.append('    <rect x="14" y="14" width="1172" height="412" fill="url(#scanlines)" opacity="0.45"/>')
    out.append("  </g>")
    out.append("</svg>")
    return "\n".join(out)


def build_mario_quest_svg() -> str:
    W, H = 1200, 360
    css = """
    @keyframes cloudDrift {
      from { transform: translateX(0px); }
      to   { transform: translateX(-180px); }
    }
    @keyframes coinSpin {
      0%, 100% { transform: scaleX(1); }
      50%      { transform: scaleX(0.25); }
    }
    @keyframes qPulse {
      0%, 100% { fill: #FFB800; }
      50%      { fill: #FFE169; }
    }
    @keyframes runLegA {
      0%, 49% { opacity: 1; }
      50%, 100% { opacity: 0; }
    }
    @keyframes runLegB {
      0%, 49% { opacity: 0; }
      50%, 100% { opacity: 1; }
    }
    /* Hide running frames during airborne windows (1.3s-2.1s, 3.2s-4.0s, 4.9s-6.1s, 7.3s-8.2s, 8.9s-11.0s over 14s) */
    @keyframes airPose {
      0%, 9%    { opacity: 0; }
      9.5%, 15% { opacity: 1; }
      15.5%, 22.5% { opacity: 0; }
      23%, 28.5% { opacity: 1; }
      29%, 34.5% { opacity: 0; }
      35%, 43.5% { opacity: 1; }
      44%, 52%  { opacity: 0; }
      52.5%, 58.5% { opacity: 1; }
      59%, 63.5% { opacity: 0; }
      64%, 78.5% { opacity: 1; }
      79%, 100% { opacity: 0; }
    }
    @keyframes groundPose {
      0%, 9%    { opacity: 1; }
      9.5%, 15% { opacity: 0; }
      15.5%, 22.5% { opacity: 1; }
      23%, 28.5% { opacity: 0; }
      29%, 34.5% { opacity: 1; }
      35%, 43.5% { opacity: 0; }
      44%, 52%  { opacity: 1; }
      52.5%, 58.5% { opacity: 0; }
      59%, 63.5% { opacity: 1; }
      64%, 78.5% { opacity: 0; }
      79%, 100% { opacity: 1; }
    }
    @keyframes score1 { 0%,13%{opacity:1} 14%,100%{opacity:0} }
    @keyframes score2 { 0%,13%{opacity:0} 14%,25%{opacity:1} 26%,100%{opacity:0} }
    @keyframes score3 { 0%,25%{opacity:0} 26%,55%{opacity:1} 56%,100%{opacity:0} }
    @keyframes score4 { 0%,55%{opacity:0} 56%,66%{opacity:1} 67%,100%{opacity:0} }
    @keyframes score5 { 0%,66%{opacity:0} 67%,100%{opacity:1} }
    .cloud-drift { animation: cloudDrift 18s linear infinite; }
    .q-pulse { animation: qPulse 0.9s steps(2) infinite; }
    .leg-a { animation: runLegA 0.28s steps(1) infinite; }
    .leg-b { animation: runLegB 0.28s steps(1) infinite; }
    .ground-pose { animation: groundPose 14s steps(1) infinite; }
    .air-pose { animation: airPose 14s steps(1) infinite; }
    .sc-1 { animation: score1 14s steps(1) infinite; }
    .sc-2 { animation: score2 14s steps(1) infinite; }
    .sc-3 { animation: score3 14s steps(1) infinite; }
    .sc-4 { animation: score4 14s steps(1) infinite; }
    .sc-5 { animation: score5 14s steps(1) infinite; }
    """

    defs = """
    <linearGradient id="marioSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#050B1C"/>
      <stop offset="65%" stop-color="#0D1E42"/>
      <stop offset="100%" stop-color="#162E5C"/>
    </linearGradient>
    <linearGradient id="pipeGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#00A86B"/>
      <stop offset="35%" stop-color="#00FFA3"/>
      <stop offset="70%" stop-color="#00B873"/>
      <stop offset="100%" stop-color="#006640"/>
    </linearGradient>
    <clipPath id="stageClip">
      <rect x="8" y="8" width="1184" height="344" rx="14"/>
    </clipPath>
    """

    out: List[str] = [svg_header(W, H, "Super Vishal Bros - World 1-1 Silicon Kingdom", css, defs)]
    out.append(f'  <rect width="{W}" height="{H}" rx="16" fill="#050811" stroke="#00D9FF" stroke-width="2" stroke-opacity="0.6"/>')
    out.append('  <g clip-path="url(#stageClip)">')
    out.append(f'    <rect x="8" y="8" width="1184" height="344" fill="url(#marioSky)"/>')
    out.extend(starfield_layer(W, 240, count=42, seed=77))

    # Parallax cyber-hills
    out.append('    <path d="M 0 296 L 110 210 L 230 296 L 340 232 L 450 296 L 620 200 L 790 296 L 920 225 L 1060 296 L 1200 218 L 1200 296 Z" fill="#0C1B38" stroke="#1C3D70" stroke-width="1.5"/>')

    # Drifting pixel clouds
    cloud_sprite = [
        "....CCCC....",
        "..CCCCCCCC..",
        ".CCCCCCCCCC.",
        "CCCCCCCCCCCC",
    ]
    out.append('    <g class="cloud-drift" opacity="0.8">')
    for cx, cy in [(140, 68), (470, 56), (820, 74), (1120, 60)]:
        out.extend(render_pixel_sprite(cloud_sprite, {"C": "#1F3F75"}, cx, cy, pixel=6))
    out.append("    </g>")

    # Arcade HUD Bar
    out.append('    <rect x="20" y="16" width="1160" height="36" rx="8" fill="#050A17" fill-opacity="0.88" stroke="#1E3563"/>')
    out.append('    <text x="38" y="38" class="mono" font-size="13" font-weight="bold" fill="#FF3B5C">PLAYER: VISHAL</text>')
    out.append('    <text x="210" y="38" class="mono" font-size="13" font-weight="bold" fill="#FFB800">WORLD 1-1: SILICON KINGDOM</text>')
    out.append('    <text x="530" y="38" class="mono" font-size="13" font-weight="bold" fill="#00D9FF">SCORE:</text>')
    for scls, sval in [("sc-1", "000400"), ("sc-2", "001200"), ("sc-3", "002850"), ("sc-4", "005400"), ("sc-5", "009999")]:
        out.append(f'    <text x="590" y="38" class="mono {scls}" font-size="13" font-weight="bold" fill="#F1F5F9">{sval}</text>')
    out.append('    <text x="720" y="38" class="mono" font-size="13" font-weight="bold" fill="#00FFA3">STAGE: SIH -&gt; PEGASUS -&gt; PRAGYAN -&gt; VEGATHON</text>')
    out.append('    <text x="1162" y="38" text-anchor="end" class="mono" font-size="13" font-weight="bold" fill="#FF2A85">♥ ♥ ♥</text>')

    # Ground floor (brick + PCB trace border)
    out.append('    <rect x="0" y="296" width="1200" height="64" fill="#101F3D"/>')
    out.append('    <rect x="0" y="296" width="1200" height="6" fill="#00FFA3"/>')
    for gx in range(0, 1200, 32):
        out.append(f'    <rect x="{gx + 1}" y="304" width="30" height="24" rx="2" fill="#1B325E" stroke="#0B152C" stroke-width="1.5"/>')
        out.append(f'    <rect x="{gx + 1}" y="330" width="30" height="24" rx="2" fill="#14264A" stroke="#0B152C" stroke-width="1.5"/>')

    # Floating brick platforms
    for bx in (304, 376, 604, 640, 712, 748):
        out.append(f'    <rect x="{bx}" y="178" width="32" height="32" rx="3" fill="#B45309" stroke="#F59E0B" stroke-width="1.8"/>')
        out.append(f'    <line x1="{bx}" y1="194" x2="{bx + 32}" y2="194" stroke="#78350F" stroke-width="2"/>')
        out.append(f'    <line x1="{bx + 16}" y1="178" x2="{bx + 16}" y2="194" stroke="#78350F" stroke-width="2"/>')

    # Mystery ? Block #1 (x=340, y=178) -> bumped at t=3.6s (keyTime ~0.257)
    out.append('    <g>')
    out.append('      <rect x="340" y="178" width="32" height="32" rx="4" class="q-pulse" stroke="#FFFBEB" stroke-width="2"/>')
    out.append('      <text x="356" y="201" text-anchor="middle" class="mono" font-size="20" font-weight="900" fill="#1E1B4B">?</text>')
    out.append('      <animateTransform attributeName="transform" type="translate" values="0,0; 0,0; 0,-12; 0,0; 0,0" keyTimes="0; 0.245; 0.26; 0.285; 1" dur="14s" repeatCount="indefinite"/>')
    out.append("    </g>")
    # Pop-out Coin #1
    out.append('    <g opacity="0">')
    out.append('      <circle cx="356" cy="166" r="10" fill="#FFD700" stroke="#FFFBEB" stroke-width="2"/>')
    out.append('      <text x="356" y="170" text-anchor="middle" class="mono" font-size="10" font-weight="bold" fill="#78350F">$</text>')
    out.append('      <text x="356" y="146" text-anchor="middle" class="mono" font-size="11" font-weight="bold" fill="#00FFA3">+250</text>')
    out.append('      <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.25;0.26;0.33;0.36;1" dur="14s" repeatCount="indefinite"/>')
    out.append('      <animateTransform attributeName="transform" type="translate" values="0,0; 0,0; 0,-38; 0,-46; 0,-46" keyTimes="0;0.25;0.31;0.36;1" dur="14s" repeatCount="indefinite"/>')
    out.append("    </g>")

    # Mystery ? Block #2 (x=676, y=178) -> bumped at t=7.78s (keyTime ~0.556)
    out.append('    <g>')
    out.append('      <rect x="676" y="178" width="32" height="32" rx="4" class="q-pulse" stroke="#FFFBEB" stroke-width="2"/>')
    out.append('      <text x="692" y="201" text-anchor="middle" class="mono" font-size="20" font-weight="900" fill="#1E1B4B">?</text>')
    out.append('      <animateTransform attributeName="transform" type="translate" values="0,0; 0,0; 0,-12; 0,0; 0,0" keyTimes="0; 0.545; 0.56; 0.585; 1" dur="14s" repeatCount="indefinite"/>')
    out.append("    </g>")
    # Pop-out AI Star #2
    out.append('    <g opacity="0">')
    out.append('      <polygon points="692,152 696,160 705,161 698,167 700,176 692,171 684,176 686,167 679,161 688,160" fill="#00D9FF" stroke="#FFFFFF" stroke-width="1.2"/>')
    out.append('      <text x="692" y="142" text-anchor="middle" class="mono" font-size="11" font-weight="bold" fill="#FFB800">AI+500</text>')
    out.append('      <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.55;0.56;0.63;0.66;1" dur="14s" repeatCount="indefinite"/>')
    out.append('      <animateTransform attributeName="transform" type="translate" values="0,0; 0,0; 0,-38; 0,-46; 0,-46" keyTimes="0;0.55;0.61;0.66;1" dur="14s" repeatCount="indefinite"/>')
    out.append("    </g>")

    # Warp Pipe #1 (FPGA) at x=480..532, y=232..296
    out.append('    <g id="pipe-1">')
    out.append('      <rect x="485" y="246" width="42" height="50" fill="url(#pipeGrad)" stroke="#053B28" stroke-width="2"/>')
    out.append('      <rect x="479" y="232" width="54" height="16" rx="3" fill="url(#pipeGrad)" stroke="#053B28" stroke-width="2"/>')
    out.append('      <text x="506" y="276" text-anchor="middle" class="mono" font-size="10" font-weight="bold" fill="#052E16">FPGA</text>')
    out.append("    </g>")

    # Warp Pipe #2 (STM32) at x=890..942, y=220..296
    out.append('    <g id="pipe-2">')
    out.append('      <rect x="895" y="234" width="42" height="62" fill="url(#pipeGrad)" stroke="#053B28" stroke-width="2"/>')
    out.append('      <rect x="889" y="220" width="54" height="16" rx="3" fill="url(#pipeGrad)" stroke="#053B28" stroke-width="2"/>')
    out.append('      <text x="916" y="268" text-anchor="middle" class="mono" font-size="9.5" font-weight="bold" fill="#052E16">STM32</text>')
    out.append("    </g>")

    # Bug Goomba Sprite (10x9)
    bug_sprite = [
        "...BBBB...",
        "..BBBBBB..",
        ".BWWBBWWB.",
        ".BWKBBKWB.",
        "BBBBBBBBBB",
        "BB.BBBB.BB",
        "...BBBB...",
        "..SS..SS..",
        ".SS....SS.",
    ]
    bug_colors = {"B": "#9D4EDD", "W": "#FFFFFF", "K": "#050811", "S": "#FF6B35"}

    # Bug #1 at x=190, y=269 (squishes at keyTime=0.14)
    out.append('    <g>')
    out.extend(render_pixel_sprite(bug_sprite, bug_colors, 190, 269, pixel=3))
    out.append('      <text x="205" y="263" text-anchor="middle" class="mono" font-size="8.5" fill="#FF2A85">BUG_01</text>')
    out.append('      <animate attributeName="opacity" values="1;1;0.35;0;0" keyTimes="0;0.135;0.15;0.20;1" dur="14s" repeatCount="indefinite"/>')
    out.append('      <animateTransform attributeName="transform" type="translate" values="0,0;0,0;0,14;0,14" keyTimes="0;0.135;0.15;1" dur="14s" repeatCount="indefinite"/>')
    out.append("    </g>")

    # Bug #2 at x=805, y=269 (squishes at keyTime=0.665)
    out.append('    <g>')
    out.extend(render_pixel_sprite(bug_sprite, bug_colors, 805, 269, pixel=3))
    out.append('      <text x="820" y="263" text-anchor="middle" class="mono" font-size="8.5" fill="#FF2A85">0xERR</text>')
    out.append('      <animate attributeName="opacity" values="1;1;0.35;0;0" keyTimes="0;0.66;0.675;0.72;1" dur="14s" repeatCount="indefinite"/>')
    out.append('      <animateTransform attributeName="transform" type="translate" values="0,0;0,0;0,14;0,14" keyTimes="0;0.66;0.675;1" dur="14s" repeatCount="indefinite"/>')
    out.append("    </g>")

    # Victory Flagpole (x=1020) & Castle (x=1068)
    out.append('    <g id="goal-castle">')
    out.append('      <rect x="1018" y="122" width="5" height="174" fill="#E2E8F0"/>')
    out.append('      <circle cx="1020.5" cy="118" r="6.5" fill="#FFB800"/>')
    # Sliding Flag
    out.append('      <g>')
    out.append('        <polygon points="1023,126 1062,140 1023,154" fill="#00FFA3"/>')
    out.append('        <text x="1032" y="143" class="mono" font-size="8.5" font-weight="bold" fill="#050811">WIN</text>')
    out.append('        <animateTransform attributeName="transform" type="translate" values="0,0;0,0;0,130;0,130" keyTimes="0;0.84;0.89;1" dur="14s" repeatCount="indefinite"/>')
    out.append("      </g>")
    # Castle body
    out.append('      <rect x="1076" y="198" width="88" height="98" fill="#1E293B" stroke="#00D9FF" stroke-width="1.5"/>')
    for tx in (1076, 1098, 1120, 1142):
        out.append(f'      <rect x="{tx}" y="184" width="14" height="14" fill="#334155" stroke="#00D9FF" stroke-width="1"/>')
    out.append('      <path d="M 1106 296 L 1106 254 A 14 14 0 0 1 1134 254 L 1134 296 Z" fill="#050811" stroke="#FFB800" stroke-width="1.5"/>')
    out.append('      <text x="1120" y="226" text-anchor="middle" class="mono" font-size="10" font-weight="bold" fill="#FFB800">CIT LAB</text>')
    out.append("    </g>")

    # Fireworks at stage clear (keyTimes 0.87..0.99)
    for fidx, (fx, fy, fcol, kt_start) in enumerate([
        (1040, 96, "#00D9FF", 0.88),
        (1110, 82, "#FFB800", 0.90),
        (1152, 112, "#FF2A85", 0.92),
    ]):
        out.append('    <g opacity="0">')
        for ang in range(0, 360, 45):
            rad = math.radians(ang)
            ex = fx + 22 * math.cos(rad)
            ey = fy + 22 * math.sin(rad)
            out.append(f'      <line x1="{fx}" y1="{fy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{fcol}" stroke-width="2.2" stroke-linecap="round"/>')
        out.append(f'      <animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{kt_start:.2f};{kt_start+0.02:.2f};{kt_start+0.07:.2f};1" dur="14s" repeatCount="indefinite"/>')
        out.append("    </g>")

    # Pixel-Art Engineer Hero (12x16 sprite at pixel=3 => 36x48)
    hero_colors = {
        "R": "#FF3B5C",  # Cap
        "W": "#FFFFFF",  # Cap emblem
        "S": "#FDBA74",  # Skin
        "G": "#00D9FF",  # Cyber goggles
        "B": "#2563EB",  # Overalls
        "Y": "#FFB800",  # Gold buttons
        "D": "#451A03",  # Boots
    }
    hero_run_a = [
        "...RRRRR....",
        "..RRWWWRRR..",
        "..SSGGGGS...",
        "..SSSSSS....",
        "...RRRR.....",
        "..RBBBBBR...",
        ".RRBYBBYBR..",
        "..SBBBBBS...",
        "...BBBBBB...",
        "..BB....BB..",
        ".DD......DD.",
        ".DDD....DDD.",
    ]
    hero_run_b = [
        "...RRRRR....",
        "..RRWWWRRR..",
        "..SSGGGGS...",
        "..SSSSSS....",
        "...RRRR.....",
        "..RBBBBBR...",
        ".RRBYBBYBR..",
        "..SBBBBBS...",
        "...BBBBBB...",
        "...BB..BB...",
        "...DD..DD...",
        "..DDD..DDD..",
    ]
    hero_jump = [
        "...RRRRR..SS",
        "..RRWWWRRRSS",
        "..SSGGGGSR..",
        "..SSSSSSR...",
        "...RRRRR....",
        ".RRBBBBBR...",
        ".SSBYBBYBR..",
        "...BBBBBB...",
        "..BB....BB..",
        ".DD......DD.",
        "............",
        "............",
    ]

    # Outer X motion: 40 -> 1090 over 0..0.90, hold 0.90..1.00
    # Inner Y motion: synchronized jumps!
    out.append('    <g id="hero-x">')
    out.append('      <animateTransform attributeName="transform" type="translate" values="40,0; 1090,0; 1090,0" keyTimes="0; 0.90; 1" dur="14s" repeatCount="indefinite"/>')
    out.append('      <g id="hero-y">')
    # Y baseline is 260 (12 rows * 3px = 36px => feet at 296!)
    # Jumps:
    # 0.00-0.09: 0
    # 0.115: -48 (stomp bug1)
    # 0.145: 0
    # 0.225: 0 -> 0.26: -52 (hit ? block 1) -> 0.29: 0
    # 0.345: 0 -> 0.39: -86 (clear pipe 1) -> 0.44: 0
    # 0.52: 0 -> 0.56: -52 (hit ? block 2) -> 0.59: 0
    # 0.635: 0 -> 0.665: -44 (stomp bug2) -> 0.69: -48 -> 0.74: -96 (clear pipe 2) -> 0.79: 0
    y_vals = "0,0; 0,0; 0,-52; 0,-28; 0,0; 0,0; 0,-54; 0,0; 0,0; 0,-86; 0,0; 0,0; 0,-54; 0,0; 0,0; 0,-46; 0,-94; 0,0; 0,0"
    y_kt = "0; 0.09; 0.115; 0.135; 0.155; 0.225; 0.26; 0.29; 0.345; 0.39; 0.44; 0.52; 0.56; 0.59; 0.635; 0.665; 0.735; 0.79; 1"
    out.append(
        f'        <animateTransform attributeName="transform" type="translate" '
        f'values="{y_vals}" keyTimes="{y_kt}" dur="14s" repeatCount="indefinite"/>'
    )
    out.append('        <g class="ground-pose">')
    out.extend(render_pixel_sprite(hero_run_a, hero_colors, 0, 260, pixel=3, cls="leg-a"))
    out.extend(render_pixel_sprite(hero_run_b, hero_colors, 0, 260, pixel=3, cls="leg-b"))
    out.append("        </g>")
    out.append('        <g class="air-pose">')
    out.extend(render_pixel_sprite(hero_jump, hero_colors, 0, 260, pixel=3))
    out.append("        </g>")
    out.append("      </g>")
    out.append("    </g>")

    out.append('    <rect x="8" y="8" width="1184" height="344" fill="url(#scanlines)" opacity="0.32"/>')
    out.append("  </g>")
    out.append("</svg>")
    return "\n".join(out)
