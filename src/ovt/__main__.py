#!/usr/bin/env python3
from chromolog import Print

from ovt.enums.messages import Messages


def run() -> None:
    """Execute script modules."""
    p = Print()
    for message in Messages:
        p.warn(message)
