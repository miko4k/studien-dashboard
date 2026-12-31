from __future__ import annotations
from datetime import date
from ampel import Ampel
from modul import Modul
from studiengang import Studiengang


class ZielService:
    """Vergleicht die Werte mit den Zielen und findet Warnsignale."""

    def __init__(self) -> None:
        # Grenzwerte aus dem Konzept (Phase 1)
        self._puffer_note = 0.2
        self._max_rueckstand = 10  # ECTS
        self._warnnote = 3.0
        self._max_pause_tage = 61  # zwei Monate

    def bewerte_notenschnitt(self, schnitt: float | None, ziel: float) -> Ampel | None:
        """Beim Ziel 2,0: unter 1,8 grün, bis 2,0 gelb, darüber rot."""
        if schnitt is None:
            return None
        if schnitt > ziel:
            return Ampel.ROT
        if schnitt >= ziel - self._puffer_note:
            return Ampel.GELB
        return Ampel.GRUEN

    def berechne_puffer(self, schnitt: float | None, ziel: float) -> float | None:
        """Wie viel Platz ist noch bis zum Zielschnitt?"""
        if schnitt is None:
            return None
        return ziel - schnitt

    def bewerte_rueckstand(self, rueckstand: float) -> Ampel:
        """Kein Rückstand grün, bis 10 ECTS gelb, darüber rot."""
        if rueckstand <= 0:
            return Ampel.GRUEN
        if rueckstand <= self._max_rueckstand:
            return Ampel.GELB
        return Ampel.ROT

    def finde_warnmodule(self, studiengang: Studiengang, stichtag: date) -> list[Modul]:
        """Sucht Noten schlechter als 3,0. Eine Anrechnung ist nie dabei."""
        warnmodule = []
        for modul in studiengang.module:
            nachweis = modul.nachweis_am(stichtag)
            if nachweis is not None and nachweis.ist_schlechter_als(self._warnnote):
                warnmodule.append(modul)
        return warnmodule

    def ist_stillstand(self, studiengang: Studiengang, studienbeginn: date, stichtag: date) -> bool:
        """Zählt ab dem letzten Abschluss, ohne Abschluss ab Studienbeginn."""
        letzter = studienbeginn
        for modul in studiengang.module:
            if modul.ist_abgeschlossen(stichtag):
                datum = modul.nachweis_am(stichtag).datum
                if datum > letzter:
                    letzter = datum
        return (stichtag - letzter).days > self._max_pause_tage
