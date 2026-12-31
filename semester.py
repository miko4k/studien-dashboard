from __future__ import annotations
from modul import Modul


class Semester:
    """Semester mit den Modulen, die darin belegt werden."""

    def __init__(self, nummer: int) -> None:
        self._nummer = nummer
        self._module: list[Modul] = []

    @property
    def nummer(self) -> int:
        return self._nummer

    @property
    def module(self) -> tuple[Modul, ...]:
        return tuple(self._module)  # Tupel, damit niemand die Liste von außen ändert

    def modul_hinzufuegen(self, modul: Modul) -> None:
        """Aggregation: Das Modul gibt es schon und wird nur zugeordnet."""
        self._module.append(modul)
