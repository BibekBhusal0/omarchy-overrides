#!/usr/bin/env python3
"""Generate an opencode theme from the active Omarchy colors.toml.

Neovim's :terminal always answers opencode's OSC 10/11 palette queries with
pure black/white, so opencode's "system" theme can never match the host
terminal inside sidekick (or any nvim terminal). Keeping one explicit custom
theme, regenerated on every Omarchy theme switch, sidesteps detection entirely.

Stdlib only, and no tomllib: the TOML is parsed with a regex so this works on
any Python >= 3.9, including whatever ships first on a fresh machine.
"""

import json
import pathlib
import re
import sys

COLORS = pathlib.Path.home() / ".local/state/omarchy/current/theme/colors.toml"
OUTPUT = pathlib.Path.home() / ".config/opencode/themes/omarchy.json"


def parse_colors_toml(path: pathlib.Path) -> dict[str, str]:
    """Parse the flat `key = "#hex"` / `key = "string"` lines of colors.toml.

    Deliberately not full TOML: tomllib needs Python >= 3.11, and colors.toml
    has never had sections, tables, or nested values. Anything unexpected is
    ignored rather than failing the hook.
    """
    result: dict[str, str] = {}
    for line in path.read_text().splitlines():
        match = re.fullmatch(r'\s*([A-Za-z0-9_]+)\s*=\s*"([^"]+)"\s*(?:#.*)?', line)
        if match:
            result[match.group(1)] = match.group(2)
    return result

FALLBACKS = {
    "background": "#111111",
    "foreground": "#eeeeee",
    "red": "#ff5555",
    "yellow": "#e5c07b",
    "green": "#98c379",
    "cyan": "#56b6c2",
    "blue": "#61afef",
    "magenta": "#c678dd",
}

def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb: tuple[float, float, float]) -> str:
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(v))) for v in rgb)

def mix(a: str, b: str, t: float) -> str:
    ar, ag, ab = hex_to_rgb(a)
    br, bg, bb = hex_to_rgb(b)
    return rgb_to_hex((ar + (br - ar) * t, ag + (bg - ag) * t, ab + (bb - ab) * t))

def color(c: dict, key: str, fallback: str) -> str:
    value = c.get(key)
    return value if isinstance(value, str) and value.startswith("#") else fallback

def main() -> None:
    c = parse_colors_toml(COLORS)

    bg = color(c, "background", FALLBACKS["background"])
    fg = color(c, "foreground", FALLBACKS["foreground"])
    muted = color(c, "muted", mix(bg, fg, 0.5))
    lighter = color(c, "lighter_background", mix(bg, fg, 0.12))
    darker = color(c, "darker_background", mix(bg, "#000000", 0.15))
    dark = color(c, "dark_background", darker)

    red = color(c, "red", FALLBACKS["red"])
    yellow = color(c, "yellow", FALLBACKS["yellow"])
    green = color(c, "green", FALLBACKS["green"])
    cyan = color(c, "cyan", FALLBACKS["cyan"])
    blue = color(c, "blue", FALLBACKS["blue"])
    magenta = color(c, "magenta", FALLBACKS["magenta"])
    bright_green = color(c, "bright_green", green)
    bright_yellow = color(c, "bright_yellow", yellow)

    if c.get("mode") == "light":
        bg1, bg2, bg3 = mix(bg, dark, 0.5), dark, muted
        added_bg = mix(bg, green, 0.14)
        removed_bg = mix(bg, red, 0.14)
        added_ln_bg = mix(bg1, green, 0.14)
        removed_ln_bg = mix(bg1, red, 0.14)
    else:
        bg1, bg2, bg3 = mix(bg, lighter, 0.5), lighter, muted
        added_bg = mix(bg, green, 0.22)
        removed_bg = mix(bg, red, 0.22)
        added_ln_bg = mix(bg1, green, 0.22)
        removed_ln_bg = mix(bg1, red, 0.22)

    def both(value: str) -> dict:
        return {"dark": value, "light": value}

    theme = {
        "primary": both(cyan),
        "secondary": both(magenta),
        "accent": both(color(c, "accent", cyan)),
        "error": both(red),
        "warning": both(bright_yellow),
        "success": both(green),
        "info": both(cyan),
        "text": both(fg),
        "textMuted": both(muted),
        "background": both(bg),
        "backgroundPanel": both(bg1),
        "backgroundElement": both(bg2),
        "border": both(bg2),
        "borderActive": both(cyan),
        "borderSubtle": both(bg1),
        "diffAdded": both(green),
        "diffRemoved": both(red),
        "diffContext": both(muted),
        "diffHunkHeader": both(cyan),
        "diffHighlightAdded": both(bright_green),
        "diffHighlightRemoved": both(red),
        "diffAddedBg": both(added_bg),
        "diffRemovedBg": both(removed_bg),
        "diffContextBg": both(bg1),
        "diffLineNumber": both(muted),
        "diffAddedLineNumberBg": both(added_ln_bg),
        "diffRemovedLineNumberBg": both(removed_ln_bg),
        "markdownText": both(fg),
        "markdownHeading": both(cyan),
        "markdownLink": both(blue),
        "markdownLinkText": both(cyan),
        "markdownCode": both(bright_green),
        "markdownBlockQuote": both(muted),
        "markdownEmph": both(magenta),
        "markdownStrong": both(fg),
        "markdownHorizontalRule": both(muted),
        "markdownListItem": both(cyan),
        "markdownListEnumeration": both(cyan),
        "markdownImage": both(blue),
        "markdownImageText": both(cyan),
        "markdownCodeBlock": both(fg),
        "syntaxComment": both(muted),
        "syntaxKeyword": both(cyan),
        "syntaxFunction": both(blue),
        "syntaxVariable": both(fg),
        "syntaxString": both(bright_green),
        "syntaxNumber": both(magenta),
        "syntaxType": both(green),
        "syntaxOperator": both(yellow),
        "syntaxPunctuation": both(fg),
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps({"$schema": "https://opencode.ai/theme.json", "theme": theme}, indent=2) + "\n"
    )
    print(f"wrote {OUTPUT}")

if __name__ == "__main__":
    sys.exit(main())
