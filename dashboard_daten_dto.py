from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from abschlussart import Abschlussart
from ampel import Ampel
from modul import Modul
from semester import Semester


@dataclass
class DashboardDatenDTO:
    """Alle Werte, die auf dem Dashboard zu sehen sind."""

    # Kopfzeile
    bezeichnung: str
    abschluss: Abschlussart
    studienbeginn: date
    stichtag: date

    # Ziel 1, ohne Noten None
    notenschnitt: float | None
    ziel_notenschnitt: float
    puffer: float | None
    schnitt_ampel: Ampel | None

    # Ziel 2
    erreichte_ects: int
    gesamt_ects: int
    soll_ects: float
    ects_rueckstand: float
    ects_ampel: Ampel
    abschlussprognose: date | None

    # Modulliste und Signale
    semester: tuple[Semester, ...]
    warnmodule: list[Modul]
    stillstand: bool
