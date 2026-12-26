# noqa: EXE002

from ovt.contracts.command import CommandI


class Dependencies(CommandI):
    """Manager for dependencies settings."""

    def list(self): pass  # noqa: D102
    def clean(self): pass  # noqa: D102
