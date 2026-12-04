"""Generate all animated GitHub profile SVGs and validate strict XML well-formedness."""

from __future__ import annotations

import pathlib
import xml.etree.ElementTree as ET

from gen_ai_and_radar import build_radar_lab_svg, build_sign_language_ai_svg
from gen_hero_and_mario import build_hero_command_svg, build_mario_quest_svg
from gen_snake_and_rpg import build_cyber_snake_svg, build_rpg_sheet_svg
from gen_trophies_skills_footer import (
    build_competitive_svg,
    build_footer_wave_svg,
    build_skill_tree_svg,
    build_trophies_svg,
)

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    outputs = {
        "01-cyber-hero-command.svg": build_hero_command_svg(),
        "02-mario-hardware-quest.svg": build_mario_quest_svg(),
        "03-cyber-snake-arcade.svg": build_cyber_snake_svg(),
        "04-rpg-character-sheet.svg": build_rpg_sheet_svg(),
        "05-boss-battles-trophies.svg": build_trophies_svg(),
        "06-tech-skill-tree.svg": build_skill_tree_svg(),
        "07-competitive-telemetry.svg": build_competitive_svg(),
        "08-footer-wave.svg": build_footer_wave_svg(),
        "09-sign-language-ai-vision.svg": build_sign_language_ai_svg(),
        "10-radar-signal-lab.svg": build_radar_lab_svg(),
    }

    total_lines = 0
    for name, content in outputs.items():
        path = ASSETS / name
        path.write_text(content + "\n", encoding="utf-8")
        ET.fromstring(content)
        lines = content.count("\n") + 1
        total_lines += lines
        print(f"Generated & validated {name}: {lines} lines ({len(content):,} bytes)")

    print(f"\nTotal SVG lines: {total_lines}")


if __name__ == "__main__":
    main()
