from enum import Enum


class Ampel(Enum):
    """Farben, mit denen der ZielService die beiden Ziele bewertet."""

    GRUEN = "grün"
    GELB = "gelb"
    ROT = "rot"
