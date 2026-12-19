"""The color palette. Every style in the tool resolves from here.

The accent appears as a line, outline or glyphs, never as a filled background,
except in histogram bars. Nothing outside this module names a color.
"""

from __future__ import annotations

from pygments.style import Style as PygmentsStyle
from pygments.token import (
    Comment,
    Error,
    Keyword,
    Name,
    Number,
    Operator,
    Punctuation,
    String,
    Token,
)

BACKGROUND = "#161826"  # banners, badges, boxes
SURFACE = "#1a1e30"  # raised surfaces sitting on the background
ACCENT = "#7f70d3"  # blurple: headings, figures, bars, rules; about 4:1 on light and dark
TEXT = "#e9e9ed"  # body text on a dark ground
MUTED = "#343856"  # dimmed dots and borders
OUTLINE = "#3d3f60"  # inactive outlines

# A 256-color terminal (Terminal.app before macOS 26) rounds BACKGROUND and
# SURFACE to pure black and navy. These greys are on its ramp, so they land as is.
BACKGROUND_256 = "#1c1c1c"
SURFACE_256 = "#262626"

# Secondary prose: about 4:1 against white and against dark grounds, so it reads on
# light and dark terminals. It replaces the dim attribute, unreadable on real displays.
TEXT_DIM = "#7d7d88"


TITLE = f"bold {ACCENT}"
HEADING = f"bold {ACCENT}"
# No color of their own: on the terminal they take its text color, light or dark, and
# inside a panel they take TEXT from the panel style.
BODY = ""
STRONG = "bold"
DETAIL = TEXT_DIM
FIGURE = ACCENT  # numbers, keys, identifiers
PATH = ACCENT  # a file the reader has to go and open
COMMAND = "bold"  # something to type
CODE = f"{ACCENT} on {SURFACE}"  # an identifier or snippet in prose

PANEL = f"{TEXT} on {BACKGROUND}"
RAISED = f"{TEXT} on {SURFACE}"

# There is no error hue: an accented border marks the result.
BORDER = OUTLINE
BORDER_ACTIVE = ACCENT
BORDER_QUIET = MUTED

BAR = ACCENT
BAR_TRACK = MUTED

STATUS_TODO = DETAIL
STATUS_DONE = f"bold {ACCENT}"
# Counts as finished, so accented like `done`, but without the bold.
STATUS_SOLVED = ACCENT

CHECK_OK = ACCENT
CHECK_WARN = DETAIL
CHECK_FAIL = f"bold {ACCENT}"


# rich styles markdown and tables with named colors by default; override them all.
RICH_OVERRIDES = {
    "markdown.block_quote": DETAIL,
    "markdown.code": CODE,
    "markdown.code_block": f"{TEXT} on {BACKGROUND}",
    "markdown.em": "italic",
    "markdown.emph": "italic",
    "markdown.h1": f"bold {ACCENT}",
    "markdown.h1.border": OUTLINE,
    "markdown.h2": f"bold {ACCENT}",
    "markdown.h3": f"bold {ACCENT}",
    "markdown.h4": ACCENT,
    "markdown.h5": ACCENT,
    "markdown.h6": DETAIL,
    "markdown.h7": DETAIL,
    "markdown.hr": OUTLINE,
    "markdown.item": BODY,
    "markdown.item.bullet": ACCENT,
    "markdown.item.number": ACCENT,
    "markdown.kbd": f"bold {ACCENT}",
    "markdown.link": ACCENT,
    "markdown.link_url": f"underline {ACCENT}",
    "markdown.list": BODY,
    "markdown.paragraph": BODY,
    "markdown.s": "strike",
    "markdown.strong": STRONG,
    "markdown.table.border": OUTLINE,
    "markdown.table.header": f"bold {ACCENT}",
    "markdown.text": BODY,
    "rule.line": ACCENT,
    "rule.text": f"bold {ACCENT}",
    "table.header": f"bold {ACCENT}",
    "table.footer": DETAIL,
    "table.title": f"bold {ACCENT}",
    "table.caption": DETAIL,
}


# Stock Pygments themes use colors outside the palette.
class SyntaxStyle(PygmentsStyle):
    background_color = BACKGROUND
    line_number_color = OUTLINE
    line_number_background_color = BACKGROUND

    styles = {  # noqa: RUF012 - the shape pygments requires
        Token: TEXT,
        Comment: f"italic {OUTLINE}",
        Keyword: f"bold {ACCENT}",
        Keyword.Constant: ACCENT,
        Name.Builtin: ACCENT,
        Name.Function: ACCENT,
        Name.Class: f"bold {ACCENT}",
        Name.Decorator: ACCENT,
        String: TEXT,
        String.Doc: f"italic {OUTLINE}",
        Number: ACCENT,
        Operator: OUTLINE,
        Punctuation: OUTLINE,
        Error: f"bold {ACCENT}",
    }


class SyntaxStyle256(SyntaxStyle):
    background_color = BACKGROUND_256
    line_number_background_color = BACKGROUND_256


SYNTAX_THEME = SyntaxStyle
SYNTAX_THEME_256 = SyntaxStyle256


def for_256_colors(style: str) -> str:
    """The same style, with the two dark surfaces swapped for their 256-color greys."""
    return style.replace(BACKGROUND, BACKGROUND_256).replace(SURFACE, SURFACE_256)


__all__ = [
    "RICH_OVERRIDES",
    "for_256_colors",
    "ACCENT",
    "BACKGROUND",
    "BACKGROUND_256",
    "BAR",
    "BAR_TRACK",
    "BODY",
    "BORDER",
    "BORDER_ACTIVE",
    "BORDER_QUIET",
    "CHECK_FAIL",
    "CHECK_OK",
    "CHECK_WARN",
    "COMMAND",
    "DETAIL",
    "FIGURE",
    "HEADING",
    "MUTED",
    "OUTLINE",
    "PANEL",
    "PATH",
    "RAISED",
    "STATUS_DONE",
    "STATUS_SOLVED",
    "STATUS_TODO",
    "STRONG",
    "SURFACE",
    "SURFACE_256",
    "SYNTAX_THEME",
    "SYNTAX_THEME_256",
    "TEXT",
    "TEXT_DIM",
    "TITLE",
]
