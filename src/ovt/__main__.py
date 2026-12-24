from chromolog import Print  # noqa: EXE002

from ovt.enums.messages import Messages


def run():
    p = Print()
    for message in Messages:
        p.warn(message)