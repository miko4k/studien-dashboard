from __future__ import annotations
from datetime import date
from leistungsnachweis import Leistungsnachweis
from pruefungsform import Pruefungsform


class Pruefungsleistung(Leistungsnachweis):
    """Benotete Prüfung in einem Modul."""

    def __init__(self, note: float, datum: date, form: Pruefungsform) -> None:
        super().__init__(datum)
        self.note = note  # ohne Unterstrich, damit der Setter prüft
        self._form = form

    @property
    def note(self) -> float:
        return self._note

    @note.setter
    def note(self, wert: float) -> None:
        if wert < 1.0:
            raise ValueError(f"Ungültige Note: {wert}")
        if wert > 5.0:
            raise ValueError(f"Ungültige Note: {wert}")
        self._note = wert

    def ist_bestanden(self) -> bool:
        return self.note <= 4.0  # ab 4,1 nicht bestanden

    def zaehlt_fuer_notenschnitt(self) -> bool:
        """Eine 5,0 zählt nicht, erst die bestandene Wiederholung geht in den Schnitt ein."""
        return self.ist_bestanden()

    def ist_schlechter_als(self, grenze: float) -> bool:
        return self.note > grenze

    def __str__(self) -> str:
        """Note mit Komma für die Modulliste."""
        return f"{self.note:.1f}".replace(".", ",")
