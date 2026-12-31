from __future__ import annotations
from datetime import date, timedelta
from studiengang import Studiengang


class Student:
    """Student mit seinen beiden Zielen: Notenschnitt und Zielende."""

    def __init__(
        self,
        studienbeginn: date,
        ziel_notenschnitt: float,
        zielende: date,
        studiengang: Studiengang,
    ) -> None:
        self._studienbeginn = studienbeginn
        self.ziel_notenschnitt = ziel_notenschnitt
        self.zielende = zielende
        self._studiengang = studiengang

    @property
    def studienbeginn(self) -> date:
        return self._studienbeginn

    @property
    def ziel_notenschnitt(self) -> float:
        return self._ziel_notenschnitt

    @ziel_notenschnitt.setter
    def ziel_notenschnitt(self, wert: float) -> None:
        if wert < 1.0:
            raise ValueError(f"Ungültiger Zielschnitt: {wert}")
        if wert > 4.0:
            raise ValueError(f"Ungültiger Zielschnitt: {wert}")
        self._ziel_notenschnitt = wert

    @property
    def zielende(self) -> date:
        return self._zielende

    @zielende.setter
    def zielende(self, wert: date) -> None:
        if wert <= self._studienbeginn:
            raise ValueError("Das Zielende muss nach dem Studienbeginn liegen.")
        self._zielende = wert

    @property
    def studiengang(self) -> Studiengang:
        return self._studiengang

    def soll_ects(self, stichtag: date) -> float:
        """ECTS, die bei gleichmäßigem Tempo erreicht sein müssten."""
        dauer = (self._zielende - self._studienbeginn).days + 1  # letzter Tag zählt mit
        tage = (stichtag - self._studienbeginn).days
        if tage < 0:
            return 0.0
        if tage > dauer:
            return self._studiengang.gesamt_ects  # nach dem Zielende
        return self._studiengang.gesamt_ects * tage / dauer

    def ects_rueckstand(self, stichtag: date) -> float:
        """Ein negativer Wert bedeutet Vorsprung."""
        return self.soll_ects(stichtag) - self._studiengang.erreichte_ects(stichtag)

    def abschlussprognose(self, stichtag: date) -> date | None:
        """Rechnet das bisherige Tempo bis zu den Gesamt-ECTS weiter."""
        ects = self._studiengang.erreichte_ects(stichtag)
        tage = (stichtag - self._studienbeginn).days
        if ects == 0 or tage <= 0:
            return None  # sonst Division durch null
        tempo = ects / tage
        return self._studienbeginn + timedelta(days=self._studiengang.gesamt_ects / tempo)
