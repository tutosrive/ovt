# noqa: EXE002
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(kw_only=True, repr=False)
class CommandI(ABC):
    """Interface to define command structure."""
    options: list[str]
    name: str

    @abstractmethod
    def clean(self):
        """Remove selected items."""
    @abstractmethod
    def list(self):
        """List available items."""
