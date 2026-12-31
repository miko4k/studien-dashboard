from __future__ import annotations
from datetime import date
from abschlussart import Abschlussart
from modul import Modul
from semester import Semester


class Studiengang:
    """Studiengang mit allen Semestern. Berechnet ECTS und Notenschnitt."""

    def __init__(self, bezeichnung: str, abschluss: Abschlussart, gesamt_ects: int) -> None:
        self._bezeichnung = bezeichnung
        self._abschluss = abschluss
        self.gesamt_ects = gesamt_ects
        self._semester: list[Semester] = []

    @property
    def bezeichnung(self) -> str:
        return self._bezeichnung

    @property
    def abschluss(self) -> Abschlussart:
        return self._abschluss

    @property
    def gesamt_ects(self) -> int:
        return self._gesamt_ects

    @gesamt_ects.setter
    def gesamt_ects(self, wert: int) -> None:
        if wert <= 0:
            raise ValueError(f"Die Gesamt-ECTS müssen größer als 0 sein: {wert}")
        self._gesamt_ects = wert

    @property
    def semester(self) -> tuple[Semester, ...]:
        return tuple(self._semester)  # Tupel, damit niemand die Liste von außen ändert

    @property
    def module(self) -> list[Modul]:
        """Sammelt die Module aus allen Semestern."""
        alle = []
        for semester in self._semester:
            for modul in semester.module:
                alle.append(modul)
        return alle

    def semester_anlegen(self, nummer: int) -> Semester:
        """Komposition: Ein Semester entsteht nur hier im Studiengang."""
        neues_semester = Semester(nummer)
        self._semester.append(neues_semester)
        return neues_semester

    def erreichte_ects(self, stichtag: date) -> int:
        """Zählt alle Module, die am Stichtag abgeschlossen waren."""
        summe = 0
        for modul in self.module:
            if modul.ist_abgeschlossen(stichtag):
                summe += modul.ects
        return summe

    def notenschnitt(self, stichtag: date) -> float | None:
        """Nach ECTS gewichtet. Ohne Noten gibt es keinen Schnitt (None)."""
        summe = 0.0
        ects = 0
        for modul in self.module:
            nachweis = modul.nachweis_am(stichtag)
            if nachweis is not None and nachweis.zaehlt_fuer_notenschnitt():
                summe += nachweis.note * modul.ects
                ects += modul.ects
        if ects == 0:
            return None
        return summe / ects
