#!/usr/bin/env python3
from chromolog import Print

from ovt.enums.messages import Messages
from ovt.ui.run_ui import draw_ui


def run() -> None:
    """Execute script modules."""
    p = Print()
    for message in Messages:
        p.warn(message)

draw_ui()
