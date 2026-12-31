from __future__ import annotations
from datetime import date
from leistungsnachweis import Leistungsnachweis


class Anrechnung(Leistungsnachweis):
    """Angerechnetes Modul ohne Note, z. B. aus der Ausbildung."""

    def __init__(self, datum: date, herkunft: str) -> None:
        super().__init__(datum)
        self._herkunft = herkunft

    def ist_bestanden(self) -> bool:
        return True

    def zaehlt_fuer_notenschnitt(self) -> bool:
        """Ohne Note gibt es nichts zu berechnen, nur die ECTS zählen."""
        return False

    def ist_schlechter_als(self, grenze: float) -> bool:
        return False  # keine Note vorhanden

    def __str__(self) -> str:
        return "angerechnet"
