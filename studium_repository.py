from __future__ import annotations
from abc import ABC, abstractmethod
from student import Student


class StudiumRepository(ABC):
    """Vorgabe für alle Datenquellen, egal ob Datei oder Datenbank."""

    @abstractmethod
    def lade(self) -> Student:
        """Liefert den Studenten, über ihn ist alles andere erreichbar."""
        pass
