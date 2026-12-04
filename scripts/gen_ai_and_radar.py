"""Generators for 09-sign-language-ai-vision.svg and 10-radar-signal-lab.svg."""

from __future__ import annotations

import math
from typing import List, Tuple
from svg_core import (
    hud_corner_brackets,
    starfield_layer,
    svg_header,
)


def build_sign_language_ai_svg() -> str:
    W, H = 1200, 360
    css = """
    @keyframes scanLineY {
      0%, 100% { transform: translateY(0px); }
      50%      { transform: translateY(218px); }
    }
    @keyframes handBob {
      0%, 100% { transform: translateY(0px) rotate(0deg); }
      50%      { transform: translateY(-6px) rotate(2deg); }
    }
    @keyframes synPulse {
      0%, 100% { stroke-opacity: 0.18; }
      50%      { stroke-opacity: 0.92; }
    }
    .scan-y { animation: scanLineY 3.6s ease-in-out infinite; }
    .hand-bob { transform-origin: 210px 205px; animation: handBob 3.2s ease-in-out infinite; }
    .syn-p { animation: synPulse 2.1s ease-in-out infinite; }
    """
    defs = """
    <linearGradient id="cvBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050811"/>
      <stop offset="100%" stop-color="#0A1429"/>
    </linearGradient>
    """
    out: List[str] = [svg_header(W, H, "Edge AI Sign Language Computer Vision Pipeline", css, defs)]
    out.append(f'  <rect width="{W}" height="{H}" rx="18" fill="url(#cvBg)" stroke="#1E3563" stroke-width="1.5"/>')
    out.extend(starfield_layer(W, H, count=30, seed=401))

    # Top Title Bar
    out.append('  <rect x="22" y="18" width="1156" height="36" rx="8" fill="#081124" stroke="#00FFA3" stroke-opacity="0.5"/>')
    out.append('  <text x="42" y="40" class="mono" font-size="13" font-weight="bold" fill="#00FFA3">🤖 EDGE AI VISION // SIGN LANGUAGE INTERPRETER (JETSON NANO)</text>')
    out.append('  <text x="1158" y="40" text-anchor="end" class="mono" font-size="11" fill="#00D9FF">MODEL: TENSORRT INT8 | 42 FPS | LATENCY: 18ms</text>')

    # PANEL 1: CAMERA VIEWFINDER + 21-POINT HAND SKELETON
    out.append('  <rect x="24" y="70" width="370" height="268" rx="12" fill="#040812" stroke="#00D9FF" stroke-opacity="0.6"/>')
    out.extend(hud_corner_brackets(24, 70, 370, 268, 14, "#00D9FF"))
    out.append('  <text x="40" y="92" class="mono" font-size="10.5" fill="#00D9FF">CAM_01 // 21-KEYPOINT HAND MESH</text>')

    # Bounding Box around hand
    out.append('  <rect x="108" y="106" width="202" height="202" rx="6" fill="none" stroke="#00FFA3" stroke-width="1.5" stroke-dasharray="10 6"/>')
    out.append('  <rect x="108" y="94" width="124" height="16" rx="3" fill="#00FFA3"/>')
    out.append('  <text x="114" y="105" class="mono" font-size="9.5" font-weight="bold" fill="#050811">HAND_LOCK 98.7%</text>')

    # 21-point hand landmarks
    pts: List[Tuple[int, int]] = [
        (206, 286),  # 0 wrist
        (174, 268), (150, 242), (134, 214), (124, 188),  # 1-4 thumb
        (182, 216), (174, 178), (168, 148), (165, 124),  # 5-8 index
        (204, 210), (204, 166), (204, 134), (204, 110),  # 9-12 middle
        (226, 218), (236, 178), (242, 148), (246, 126),  # 13-16 ring
        (246, 232), (262, 202), (272, 178), (280, 158),  # 17-20 pinky
    ]
    bones = [
        (0, 1), (1, 2), (2, 3), (3, 4),
        (0, 5), (5, 6), (6, 7), (7, 8),
        (0, 9), (9, 10), (10, 11), (11, 12),
        (0, 13), (13, 14), (14, 15), (15, 16),
        (0, 17), (17, 18), (18, 19), (19, 20),
        (5, 9), (9, 13), (13, 17),
    ]
    out.append('  <g class="hand-bob">')
    for a, b in bones:
        x1, y1 = pts[a]
        x2, y2 = pts[b]
        out.append(f'    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#00D9FF" stroke-width="2.4" stroke-linecap="round"/>')
    for idx, (px, py) in enumerate(pts):
        pcol = "#FFB800" if idx in (4, 8, 12, 16, 20) else "#00FFA3"
        out.append(f'    <circle cx="{px}" cy="{py}" r="4.2" fill="{pcol}" stroke="#050811" stroke-width="1.2"/>')
    out.append("  </g>")
    out.append('  <line x1="36" y1="104" x2="382" y2="104" stroke="#00FFA3" stroke-width="1.8" opacity="0.65" class="scan-y"/>')

    # PANEL 2: NEURAL NETWORK INFERENCE GRAPH
    out.append('  <rect x="414" y="70" width="388" height="268" rx="12" fill="#081022" stroke="#9D4EDD" stroke-opacity="0.65"/>')
    out.append('  <text x="430" y="92" class="mono" font-size="10.5" font-weight="bold" fill="#9D4EDD">SPATIOTEMPORAL CNN + LSTM GRAPH</text>')

    layers = [
        (468, 5, "#00D9FF", "IN[63]"),
        (560, 7, "#9D4EDD", "CONV1D"),
        (652, 6, "#FF2A85", "LSTM"),
        (744, 4, "#00FFA3", "SOFTMAX"),
    ]
    layer_coords: List[List[Tuple[float, float]]] = []
    for lx, count, lcol, ltag in layers:
        ys = []
        top = 205 - (count - 1) * 17
        for i in range(count):
            ys.append((float(lx), float(top + i * 34)))
        layer_coords.append(ys)
        out.append(f'  <text x="{lx}" y="324" text-anchor="middle" class="mono" font-size="9.5" fill="{lcol}">{ltag}</text>')

    # Synapses
    for l_idx in range(len(layer_coords) - 1):
        for i, (x1, y1) in enumerate(layer_coords[l_idx]):
            for j, (x2, y2) in enumerate(layer_coords[l_idx + 1]):
                delay = ((i + j + l_idx) % 5) * 0.35
                scol = "#00D9FF" if (i + j) % 2 == 0 else "#9D4EDD"
                out.append(f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{scol}" stroke-width="1.1" class="syn-p" style="animation-delay:{delay:.2f}s"/>')

    # Neurons
    for l_idx, coords in enumerate(layer_coords):
        lcol = layers[l_idx][2]
        for nx, ny in coords:
            out.append(f'  <circle cx="{nx}" cy="{ny}" r="7.5" fill="#050811" stroke="{lcol}" stroke-width="2.2"/>')
            out.append(f'  <circle cx="{nx}" cy="{ny}" r="3" fill="{lcol}"/>')

    # PANEL 3: REAL-TIME TRANSLATION OUTPUT
    out.append('  <rect x="822" y="70" width="354" height="268" rx="12" fill="#081022" stroke="#00FFA3" stroke-opacity="0.6"/>')
    out.extend(hud_corner_brackets(822, 70, 354, 268, 14, "#FFB800"))
    out.append('  <text x="840" y="92" class="mono" font-size="10.5" font-weight="bold" fill="#FFB800">DECODED SIGN STREAM</text>')
    out.append('  <rect x="840" y="108" width="318" height="58" rx="8" fill="#040812" stroke="#00FFA3"/>')
    out.append('  <text x="854" y="130" class="mono" font-size="10" fill="#94A3B8">PREDICTED_TOKEN:</text>')
    out.append('  <text x="854" y="154" class="sans" font-size="22" font-weight="900" fill="#00FFA3">"HELLO, WORLD!"</text>')

    preds = [
        ("HELLO", 98.7, "#00FFA3"),
        ("THANK YOU", 95.4, "#00D9FF"),
        ("ENGINEER", 92.8, "#FFB800"),
        ("FUTURE", 89.2, "#9D4EDD"),
    ]
    py = 192
    for plbl, ppct, pcol in preds:
        out.append(f'  <text x="842" y="{py}" class="mono" font-size="10.5" fill="#F1F5F9">{plbl}</text>')
        out.append(f'  <text x="1156" y="{py}" text-anchor="end" class="mono" font-size="10.5" font-weight="bold" fill="{pcol}">{ppct:.1f}%</text>')
        out.append(f'  <rect x="842" y="{py + 6}" width="314" height="8" rx="4" fill="#0D1933"/>')
        pw = 314 * ppct / 100.0
        out.append(f'  <rect x="842" y="{py + 6}" width="{pw:.1f}" height="8" rx="4" fill="{pcol}"/>')
        py += 34

    out.append("</svg>")
    return "\n".join(out)


def build_radar_lab_svg() -> str:
    W, H = 1200, 340
    css = """
    @keyframes chirpMove {
      from { transform: translateX(0px); }
      to   { transform: translateX(-90px); }
    }
    .chirp-scroll { animation: chirpMove 2.4s linear infinite; }
    """
    defs = """
    <linearGradient id="radLabBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050811"/>
      <stop offset="100%" stop-color="#0A142A"/>
    </linearGradient>
    <clipPath id="chirpClip"><rect x="38" y="104" width="340" height="190" rx="8"/></clipPath>
    """
    out: List[str] = [svg_header(W, H, "FMCW Radar Signal Processing Lab", css, defs)]
    out.append(f'  <rect width="{W}" height="{H}" rx="18" fill="url(#radLabBg)" stroke="#1E3563" stroke-width="1.5"/>')

    out.append('  <rect x="22" y="16" width="1156" height="36" rx="8" fill="#081124" stroke="#00D9FF" stroke-opacity="0.5"/>')
    out.append('  <text x="42" y="38" class="mono" font-size="13" font-weight="bold" fill="#00D9FF">📡 RF &amp; RADAR LAB // SCRATCH-BUILT FMCW DSP PIPELINE</text>')
    out.append('  <text x="1158" y="38" text-anchor="end" class="mono" font-size="11" fill="#FFB800">BW: 250 MHz | FFT: 1024-PT | CST STUDIO VERIFIED</text>')

    # Panel 1: Sawtooth Chirp Waveform
    out.append('  <rect x="24" y="68" width="368" height="248" rx="12" fill="#081022" stroke="#1E3563"/>')
    out.append('  <text x="40" y="90" class="mono" font-size="10.5" font-weight="bold" fill="#00FFA3">TX/RX FMCW CHIRP SAWTOOTH</text>')
    out.append('  <rect x="38" y="104" width="340" height="190" rx="8" fill="#040812" stroke="#16294C"/>')

    saw_tx = []
    saw_rx = []
    for k in range(6):
        x0 = 38 + k * 90
        saw_tx.append(f"M {x0} 266 L {x0 + 78} 130 L {x0 + 78} 266 L {x0 + 90} 266")
        saw_rx.append(f"M {x0 + 12} 266 L {x0 + 90} 130 L {x0 + 90} 266")
    out.append('  <g clip-path="url(#chirpClip)">')
    out.append('    <g class="chirp-scroll">')
    out.append(f'      <path d="{" ".join(saw_tx)}" fill="none" stroke="#00D9FF" stroke-width="2.2"/>')
    out.append(f'      <path d="{" ".join(saw_rx)}" fill="none" stroke="#FF6B35" stroke-width="1.8" stroke-dasharray="5 3"/>')
    out.append("    </g>")
    out.append("  </g>")
    out.append('  <text x="48" y="284" class="mono" font-size="9.5" fill="#00D9FF">── TX CHIRP   - - RX ECHO (Δf BEAT)</text>')

    # Panel 2: Range-Doppler Waterfall Matrix (16x8 cells pulsing)
    out.append('  <rect x="414" y="68" width="372" height="248" rx="12" fill="#081022" stroke="#1E3563"/>')
    out.append('  <text x="430" y="90" class="mono" font-size="10.5" font-weight="bold" fill="#FFB800">RANGE-DOPPLER 2D-FFT SPECTRUM</text>')
    out.append('  <rect x="428" y="104" width="344" height="190" rx="8" fill="#040812" stroke="#16294C"/>')
    heat_cols = ["#0A1936", "#0D3B66", "#00A896", "#00FFA3", "#FFB800", "#FF2A85"]
    for row in range(8):
        for col in range(16):
            hx = 440 + col * 20
            hy = 114 + row * 21
            # Simulate two Doppler targets around (col=5,row=3) and (col=11,row=5)
            d1 = abs(col - 5) + abs(row - 3)
            d2 = abs(col - 11) + abs(row - 5)
            d = min(d1, d2)
            idx = max(0, 5 - d)
            hcol = heat_cols[idx]
            op_min = 0.45 if idx >= 3 else 0.25
            dur = 1.4 + (col % 4) * 0.35
            out.append(
                f'  <rect x="{hx}" y="{hy}" width="17" height="18" rx="3" fill="{hcol}" opacity="{op_min}">'
                f'<animate attributeName="opacity" values="{op_min};0.95;{op_min}" dur="{dur:.2f}s" begin="{(row*0.1):.2f}s" repeatCount="indefinite"/></rect>'
            )
    out.append('  <text x="440" y="288" class="mono" font-size="9.5" fill="#94A3B8">VEL (m/s) vs RANGE (m) • TARGETS: 2 LOCKED</text>')

    # Panel 3: Polar Antenna Radiation Pattern (CST Studio style)
    pcx, pcy = 992, 198
    out.append('  <rect x="808" y="68" width="368" height="248" rx="12" fill="#081022" stroke="#1E3563"/>')
    out.append('  <text x="824" y="90" class="mono" font-size="10.5" font-weight="bold" fill="#FF2A85">ANTENNA RADIATION GAIN (dBi)</text>')
    for rr in (84, 62, 40, 18):
        out.append(f'  <circle cx="{pcx}" cy="{pcy}" r="{rr}" fill="none" stroke="#182F58" stroke-width="1"/>')
    out.append(f'  <line x1="{pcx - 90}" y1="{pcy}" x2="{pcx + 90}" y2="{pcy}" stroke="#182F58"/>')
    out.append(f'  <line x1="{pcx}" y1="{pcy - 90}" x2="{pcx}" y2="{pcy + 90}" stroke="#182F58"/>')

    # Main lobe + side lobes polar curve
    lobe_pts: List[str] = []
    for deg in range(0, 360, 5):
        rad = math.radians(deg)
        # Main beam pointing up (-90 deg => sin = -1)
        gain = 18 + 64 * (max(0.0, math.cos(rad + math.pi / 2)) ** 3) + 18 * abs(math.sin(2 * rad))
        px = pcx + gain * math.cos(rad)
        py = pcy + gain * math.sin(rad)
        lobe_pts.append(f"{px:.1f},{py:.1f}")
    out.append(f'  <polygon points="{" ".join(lobe_pts)}" fill="#FF2A85" fill-opacity="0.25" stroke="#FF2A85" stroke-width="2" filter="url(#glow-cyan)">')
    out.append(f'    <animateTransform attributeName="transform" type="rotate" values="-18 {pcx} {pcy}; 18 {pcx} {pcy}; -18 {pcx} {pcy}" dur="4.5s" repeatCount="indefinite"/>')
    out.append("  </polygon>")
    out.append(f'  <circle cx="{pcx}" cy="{pcy}" r="4" fill="#00FFA3"/>')
    out.append('  <text x="824" y="302" class="mono" font-size="9.5" fill="#00FFA3">PEAK GAIN: +14.2 dBi | HPBW: 28°</text>')

    out.append("</svg>")
    return "\n".join(out)
