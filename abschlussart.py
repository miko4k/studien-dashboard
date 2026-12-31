from enum import Enum


class Abschlussart(Enum):
    """Mögliche Abschlüsse. Der Text dahinter steht so in der JSON-Datei."""

    BACHELOR_OF_SCIENCE = "Bachelor of Science"
    BACHELOR_OF_ARTS = "Bachelor of Arts"
    BACHELOR_OF_ENGINEERING = "Bachelor of Engineering"
    MASTER_OF_SCIENCE = "Master of Science"
    MASTER_OF_ARTS = "Master of Arts"
