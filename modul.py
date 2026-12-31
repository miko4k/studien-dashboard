from __future__ import annotations
from datetime import date
from anrechnung import Anrechnung
from leistungsnachweis import Leistungsnachweis
from pruefungsform import Pruefungsform
from pruefungsleistung import Pruefungsleistung


class Modul:
    """Modul, das seinen Leistungsnachweis selbst erzeugt (Komposition)."""

    def __init__(self, titel: str, ects: int) -> None:
        self._titel = titel
        self.ects = ects
        self._leistungsnachweis: Leistungsnachweis | None = None  # None = noch offen

    @property
    def titel(self) -> str:
        return self._titel

    @property
    def ects(self) -> int:
        return self._ects

    @ects.setter
    def ects(self, wert: int) -> None:
        if wert <= 0:
            raise ValueError(f"Die ECTS eines Moduls müssen größer als 0 sein: {wert}")
        self._ects = wert

    def nachweis_am(self, stichtag: date) -> Leistungsnachweis | None:
        """Liefert den Nachweis nur, wenn er am Stichtag schon vorlag."""
        if self._leistungsnachweis is None:
            return None
        if self._leistungsnachweis.datum > stichtag:
            return None
        return self._leistungsnachweis

    def ist_abgeschlossen(self, stichtag: date) -> bool:
        """Abgeschlossen heißt: Am Stichtag lag ein bestandener Nachweis vor."""
        nachweis = self.nachweis_am(stichtag)
        if nachweis is None:
            return False
        return nachweis.ist_bestanden()

    def pruefung_eintragen(self, note: float, datum: date, form: Pruefungsform) -> None:
        """Eine Wiederholung ersetzt das alte Ergebnis."""
        self._leistungsnachweis = Pruefungsleistung(note, datum, form)

    def anrechnung_eintragen(self, datum: date, herkunft: str) -> None:
        """Trägt das Modul als angerechnet ein."""
        self._leistungsnachweis = Anrechnung(datum, herkunft)
