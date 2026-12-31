from enum import Enum


class Pruefungsform(Enum):
    """Mögliche Prüfungsformen. Der Text dahinter steht so in der JSON-Datei."""

    KLAUSUR = "Klausur"
    HAUSARBEIT = "Hausarbeit"
    FALLSTUDIE = "Fallstudie"
    PORTFOLIO = "Portfolio"
    PROJEKTBERICHT = "Projektbericht"
