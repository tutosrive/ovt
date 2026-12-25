from enum import StrEnum


class Messages(StrEnum):
    """App messages."""
    WARN_UNDER_DEV = "Project under development, just reserving pypi name"
    WARN_REPO_DEV = "Check development status: https://github.com/tutosrive/ovt"
