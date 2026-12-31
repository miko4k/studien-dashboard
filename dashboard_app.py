from __future__ import annotations
from datetime import date
from pathlib import Path
from dashboard_controller import DashboardController
from dashboard_view import DashboardView
from json_studium_repository import JsonStudiumRepository
from ziel_service import ZielService

# Pfad ab dieser Datei, damit der Start aus jedem Ordner klappt
DATEI = Path(__file__).parent / "beispiel.json"
STICHTAG = date(2027, 11, 30)  # fiktiver Stand, für eigene Daten date.today()


class DashboardApp:
    """Startet das Programm und setzt die Schichten zusammen."""

    def start(self) -> None:
        """Zeigt das Dashboard oder bei einem Ladefehler die Meldung."""
        repo = JsonStudiumRepository(str(DATEI))
        service = ZielService()
        controller = DashboardController(service, repo)
        view = DashboardView()

        try:
            daten = controller.lade_dashboard_daten(STICHTAG)
        except ValueError as e:
            view.zeige_fehler(str(e))
            return
        view.zeige(daten)


if __name__ == "__main__":
    DashboardApp().start()
