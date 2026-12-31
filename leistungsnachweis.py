from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import date


class Leistungsnachweis(ABC):
    """Gemeinsame Basis: Ein Modul wird durch Prüfung oder Anrechnung abgeschlossen."""

    def __init__(self, datum: date) -> None:
        self._datum = datum

    @property
    def datum(self) -> date:
        return self._datum

    @abstractmethod
    def ist_bestanden(self) -> bool:
        """Reicht der Nachweis, um das Modul abzuschließen?"""
        pass

    @abstractmethod
    def zaehlt_fuer_notenschnitt(self) -> bool:
        """Geht der Nachweis in den Schnitt ein?"""
        pass

    @abstractmethod
    def ist_schlechter_als(self, grenze: float) -> bool:
        """Liegt eine Note über der Grenze? Wird für die Warnmodule gebraucht."""
        pass
