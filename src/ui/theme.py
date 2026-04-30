"""Visual configuration."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Dict

@dataclass(frozen=True)
class ColorTheme:
    background: str = "#F5F3EF"
    surface: str = "#FFFFFF"
    primary: str = "#8B7355"
    text_main: str = "#2C2416"

@dataclass(frozen=True)
class ClockStyle:
    name: str
    face_color: str
    border_color: str
    border_width: int
    hour_hand_color: str
    minute_hand_color: str
    second_hand_color: str
    mark_color: str
    text_color: str
    subdial_color: str

CLOCK_STYLES: Dict[str, ClockStyle] = {
    "classic": ClockStyle("Clásico", "#FDFCFA", "#8B7355", 4, "#2C2416", "#4A3F35", "#C85A54", "#8B7355", "#2C2416", "#8B7355"),
    "modern": ClockStyle("Moderno", "#FFFFFF", "#A89080", 3, "#2C2416", "#6B5D4F", "#C85A54", "#D4C4B0", "#2C2416", "#A89080"),
    "dark": ClockStyle("Oscuro", "#2C2416", "#C9A882", 4, "#F5F3EF", "#D4C4B0", "#C85A54", "#C9A882", "#F5F3EF", "#C9A882"),
    "elegant": ClockStyle("Elegante", "#FAF8F5", "#C9A882", 4, "#8B7355", "#A89080", "#C85A54", "#C9A882", "#8B7355", "#C9A882"),
    "minimal": ClockStyle("Minimalista", "#FAFAFA", "#6B5D4F", 2, "#2C2416", "#4A3F35", "#9B8B7E", "#E0D5C7", "#2C2416", "#6B5D4F"),
}

THEME = ColorTheme()
