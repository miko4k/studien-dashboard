from __future__ import annotations
import json
from datetime import date
from pathlib import Path
from abschlussart import Abschlussart
from modul import Modul
from pruefungsform import Pruefungsform
from student import Student
from studiengang import Studiengang
from studium_repository import StudiumRepository


class JsonStudiumRepository(StudiumRepository):
    """Baut die Objekte aus der von Hand gepflegten JSON-Datei auf."""

    def __init__(self, dateipfad: str) -> None:
        self._dateipfad = Path(dateipfad)

    def lade(self) -> Student:
        """Wandelt alle Fehler in ValueError um, damit die App nur diesen abfangen muss."""
        if not self._dateipfad.exists():
            raise ValueError(f"Die Datei {self._dateipfad} wurde nicht gefunden.")

        try:
            with self._dateipfad.open("r", encoding="utf-8") as datei:
                daten = json.load(datei)
            return self._baue_student(daten)
        except json.JSONDecodeError as e:
            raise ValueError(f"Die Datei ist kein gültiges JSON. Bitte Zeile {e.lineno} prüfen.")
        except UnicodeDecodeError:
            raise ValueError("Die Datei ist nicht im Format UTF-8 gespeichert.")
        except KeyError as e:
            raise ValueError(f"In der Datei fehlt das Feld {e}.")
        except TypeError:
            raise ValueError(
                "Ein Wert in der Datei hat den falschen Typ. "
                "Zahlen stehen ohne Anführungszeichen und mit Punkt, z. B. 1.7."
            )

    def _baue_student(self, daten: dict) -> Student:
        """Erzeugt den Studenten mit seinen Zielen."""
        student = daten["student"]
        return Student(
            self._lies_datum(student["studienbeginn"]),
            student["ziel_notenschnitt"],
            self._lies_datum(student["zielende"]),
            self._baue_studiengang(daten["studiengang"]),
        )

    def _baue_studiengang(self, daten: dict) -> Studiengang:
        """Legt die Semester an und ordnet ihnen die Module zu."""
        studiengang = Studiengang(
            daten["bezeichnung"],
            self._lies_abschluss(daten["abschluss"]),
            daten["gesamt_ects"],
        )
        for semester_daten in daten["semester"]:
            semester = studiengang.semester_anlegen(semester_daten["nummer"])
            for modul_daten in semester_daten["module"]:
                semester.modul_hinzufuegen(self._baue_modul(modul_daten))
        return studiengang

    def _baue_modul(self, daten: dict) -> Modul:
        """Das Feld typ entscheidet, ob es eine Prüfung oder eine Anrechnung ist."""
        modul = Modul(daten["titel"], daten["ects"])
        nachweis = daten["leistungsnachweis"]
        if nachweis is None:
            return modul  # noch offen

        datum = self._lies_datum(nachweis["datum"])
        if nachweis["typ"] == "pruefung":
            form = self._lies_form(nachweis["form"])
            modul.pruefung_eintragen(nachweis["note"], datum, form)
        elif nachweis["typ"] == "anrechnung":
            modul.anrechnung_eintragen(datum, nachweis["herkunft"])
        else:
            raise ValueError(f"Unbekannter Typ beim Leistungsnachweis: {nachweis['typ']}")
        return modul

    def _lies_datum(self, text: str) -> date:
        try:
            return date.fromisoformat(text)
        except ValueError:
            raise ValueError(f"Ungültiges Datum (richtig ist JJJJ-MM-TT): {text}")

    def _lies_abschluss(self, text: str) -> Abschlussart:
        try:
            return Abschlussart(text)
        except ValueError:
            raise ValueError(f"Unbekannte Abschlussart: {text}")

    def _lies_form(self, text: str) -> Pruefungsform:
        try:
            return Pruefungsform(text)
        except ValueError:
            raise ValueError(f"Unbekannte Prüfungsform: {text}")
