from __future__ import annotations
from datetime import date
from dashboard_daten_dto import DashboardDatenDTO
from studium_repository import StudiumRepository
from ziel_service import ZielService


class DashboardController:
    """Holt die Daten, lässt sie bewerten und reicht sie als DTO weiter."""

    def __init__(self, service: ZielService, repository: StudiumRepository) -> None:
        self._service = service
        self._repository = repository

    def lade_dashboard_daten(self, stichtag: date) -> DashboardDatenDTO:
        """Lädt alles neu und füllt das DTO mit den Werten zum Stichtag."""
        student = self._repository.lade()
        studiengang = student.studiengang

        schnitt = studiengang.notenschnitt(stichtag)
        ziel = student.ziel_notenschnitt
        rueckstand = student.ects_rueckstand(stichtag)

        return DashboardDatenDTO(
            bezeichnung=studiengang.bezeichnung,
            abschluss=studiengang.abschluss,
            studienbeginn=student.studienbeginn,
            stichtag=stichtag,
            notenschnitt=schnitt,
            ziel_notenschnitt=ziel,
            puffer=self._service.berechne_puffer(schnitt, ziel),
            schnitt_ampel=self._service.bewerte_notenschnitt(schnitt, ziel),
            erreichte_ects=studiengang.erreichte_ects(stichtag),
            gesamt_ects=studiengang.gesamt_ects,
            soll_ects=student.soll_ects(stichtag),
            ects_rueckstand=rueckstand,
            ects_ampel=self._service.bewerte_rueckstand(rueckstand),
            abschlussprognose=student.abschlussprognose(stichtag),
            semester=studiengang.semester,
            warnmodule=self._service.finde_warnmodule(studiengang, stichtag),
            stillstand=self._service.ist_stillstand(studiengang, student.studienbeginn, stichtag),
        )
