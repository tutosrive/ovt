# noqa: EXE002
from enum import Enum

from textual.color import Color


class Colors(Enum):
    """App Colors Palette."""
    MAIN_BG=Color.parse("#180030")
    ICON_BG=Color.parse("#8338FF")
    CHECKBOX_BG=Color.parse("#E5D7F7")
    TEXT_TILE=Color.parse("#9B4DFF")
    TEXT_WARNING=Color.parse("#F2EA5E")
    TEXT_LIST=Color.parse("#27C455")
    BTN_SUCCESS=Color.parse("#22A64F")
    BTN_DARNGER=Color.parse("#DC314A")
    BTN_WARNING=Color.parse("#EDE30B")
    WHITE=Color.parse("#FFFFFF")
    BLACK=Color.parse("#000000")
