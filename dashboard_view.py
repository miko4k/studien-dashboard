from __future__ import annotations
import tkinter as tk
from datetime import date
from tkinter import messagebox
from ampel import Ampel
from dashboard_daten_dto import DashboardDatenDTO

# Schrift und Hintergrund fest setzen, sonst ist der Text im Dark Mode nicht lesbar
HINTERGRUND = "white"
SCHRIFT = "black"
GRUEN = "pale green"
GELB = "khaki"
ROT = "light coral"
BLAU = "light sky blue"
GRAU = "light grey"
FARBEN = {Ampel.GRUEN: GRUEN, Ampel.GELB: GELB, Ampel.ROT: ROT}

# Balken in Pixeln
RAND = 30
BREITE = 380


class DashboardView:
    """Fenster mit zwei Karten, Modulliste, Signalen und Regeln."""

    def __init__(self) -> None:
        self._fenster = tk.Tk()
        self._fenster.title("Studien-Dashboard")
        self._fenster.configure(bg=HINTERGRUND, padx=15, pady=10)

    def zeige(self, daten: DashboardDatenDTO) -> None:
        """Baut alle Bereiche auf und öffnet das Fenster."""
        self._zeige_kopf(daten)

        oben = tk.Frame(self._fenster, bg=HINTERGRUND)
        oben.pack(fill="x", pady=10)
        self._zeige_noten(oben, daten)
        self._zeige_ects(oben, daten)

        unten = tk.Frame(self._fenster, bg=HINTERGRUND)
        unten.pack(fill="both", expand=True)
        self._zeige_module(unten, daten)
        rechts = tk.Frame(unten, bg=HINTERGRUND)
        rechts.pack(side="left", fill="y")
        self._zeige_signale(rechts, daten)
        self._zeige_regeln(rechts)

        self._fenster.mainloop()

    def zeige_fehler(self, meldung: str) -> None:
        """Zeigt nur die Meldung an, z. B. wenn die JSON-Datei fehlt."""
        self._fenster.withdraw()  # leeres Fenster ausblenden
        messagebox.showerror("Daten konnten nicht geladen werden", meldung)
        self._fenster.destroy()

    def _zeige_kopf(self, daten: DashboardDatenDTO) -> None:
        """Titel, Studiengang, Studienbeginn und Stand."""
        studium = f"{daten.abschluss.value} {daten.bezeichnung} · {daten.gesamt_ects} ECTS"
        beginn = f"Studienbeginn {self._datum(daten.studienbeginn)}"
        stand = f"Stand: {self._datum(daten.stichtag)}"
        if daten.stichtag != date.today():
            stand += " (fiktiver Stand)"
        self._text(self._fenster, "Mein Studiendashboard", 18, "bold").pack(anchor="w")
        self._text(self._fenster, f"{studium} · {beginn} · {stand}").pack(anchor="w")

    def _zeige_noten(self, eltern: tk.Frame, daten: DashboardDatenDTO) -> None:
        """Karte für Ziel 1: Schnitt, Ampel und Farbskala von 1,0 bis 4,0."""
        karte = self._kasten(eltern, "Notendurchschnitt")
        karte.pack(side="left", fill="both", expand=True, padx=(0, 10))

        if daten.notenschnitt is None:
            self._zeige_wert(karte, "–", "noch keine Note", GRAU)
        else:
            ziel = self._eine_stelle(daten.ziel_notenschnitt)
            puffer = self._zwei_stellen(daten.puffer)
            if daten.schnitt_ampel == Ampel.GRUEN:
                text = f"grün · {puffer} Puffer bis {ziel}"
            elif daten.schnitt_ampel == Ampel.GELB:
                text = f"gelb · nur {puffer} Puffer bis {ziel}"
            else:
                text = f"rot · Ziel {ziel} aktuell verfehlt"
            schnitt = self._zwei_stellen(daten.notenschnitt)
            self._zeige_wert(karte, schnitt, text, FARBEN[daten.schnitt_ampel])

        x1 = self._position(1.0, 1, 4)
        x2 = self._position(1.8, 1, 4)
        x3 = self._position(2.0, 1, 4)
        x4 = self._position(4.0, 1, 4)
        skala = self._zeichenflaeche(karte)
        skala.create_rectangle(x1, 5, x2, 20, fill=GRUEN, outline=SCHRIFT)
        skala.create_rectangle(x2, 5, x3, 20, fill=GELB, outline=SCHRIFT)
        skala.create_rectangle(x3, 5, x4, 20, fill=ROT, outline=SCHRIFT)
        skala.create_text(x1, 32, text="1,0", fill=SCHRIFT)
        skala.create_text(x2, 32, text="1,8", fill=SCHRIFT)
        skala.create_text(x3, 32, text="2,0", fill=SCHRIFT)
        skala.create_text(x4, 32, text="4,0", fill=SCHRIFT)
        if daten.notenschnitt is not None:
            x = self._position(daten.notenschnitt, 1, 4)
            skala.create_line(x, 0, x, 25, width=3, fill=SCHRIFT)

    def _zeige_ects(self, eltern: tk.Frame, daten: DashboardDatenDTO) -> None:
        """Karte für Ziel 2: ECTS, Ampel, Balken mit Soll und Prognose."""
        karte = self._kasten(eltern, "Studiendauer")
        karte.pack(side="left", fill="both", expand=True)

        if daten.ects_ampel == Ampel.GRUEN:
            text = "grün · kein Rückstand"
        else:
            rueckstand = self._eine_stelle(daten.ects_rueckstand)
            text = f"{daten.ects_ampel.value} · {rueckstand} ECTS Rückstand"
        ects = f"{daten.erreichte_ects} / {daten.gesamt_ects} ECTS"
        self._zeige_wert(karte, ects, text, FARBEN[daten.ects_ampel])

        gesamt = daten.gesamt_ects
        x1 = self._position(0, 0, gesamt)
        x2 = self._position(daten.erreichte_ects, 0, gesamt)
        x3 = self._position(gesamt, 0, gesamt)
        soll = self._position(daten.soll_ects, 0, gesamt)
        balken = self._zeichenflaeche(karte)
        balken.create_rectangle(x1, 5, x3, 20, fill=GRAU, outline=SCHRIFT)
        balken.create_rectangle(x1, 5, x2, 20, fill=BLAU, outline=SCHRIFT)
        balken.create_line(soll, 0, soll, 25, width=3, fill=SCHRIFT)
        balken.create_text(x1, 32, text="0", fill=SCHRIFT)
        balken.create_text(x3, 32, text=str(gesamt), fill=SCHRIFT)
        soll_text = f"Soll {self._eine_stelle(daten.soll_ects)}"
        balken.create_text(soll, 48, text=soll_text, fill=SCHRIFT)

        prognose = "noch nicht möglich"
        if daten.abschlussprognose is not None:
            prognose = self._datum(daten.abschlussprognose)
        self._text(karte, f"Prognose Abschluss: {prognose}").pack(anchor="w")

    def _zeige_module(self, eltern: tk.Frame, daten: DashboardDatenDTO) -> None:
        """Scrollbare Liste aller Module, Warnmodule in Rot."""
        kasten = self._kasten(eltern, "Module")
        kasten.pack(side="left", fill="both", expand=True, padx=(0, 10))

        kopf = self._tabelle(kasten, 1)
        kopf.insert("end", "Sem\tModul\tECTS\tDatum\tNote")
        kopf.configure(bg=GRAU, state="disabled")
        kopf.pack(anchor="w")

        liste = self._tabelle(kasten, 16)
        for semester in daten.semester:
            for modul in semester.module:
                nachweis = modul.nachweis_am(daten.stichtag)
                if nachweis is None:
                    ergebnis = "–\toffen"
                else:
                    ergebnis = f"{self._datum(nachweis.datum)}\t{nachweis}"
                zeile = f"{semester.nummer}\t{modul.titel}\t{modul.ects}\t{ergebnis}"
                if modul in daten.warnmodule:
                    liste.insert("end", f"{zeile}\tRot\n", "rot")
                else:
                    liste.insert("end", f"{zeile}\n")
        liste.configure(state="disabled")  # nur lesen

        leiste = tk.Scrollbar(kasten, command=liste.yview)
        liste.configure(yscrollcommand=leiste.set)
        liste.pack(side="left", fill="y")
        leiste.pack(side="left", fill="y")

    def _zeige_signale(self, eltern: tk.Frame, daten: DashboardDatenDTO) -> None:
        """Fasst zusammen, was gerade auffällt."""
        kasten = self._kasten(eltern, "Signale")
        kasten.pack(fill="x", pady=(0, 10))
        stufen = {Ampel.GRUEN: "OK", Ampel.GELB: "Gelb", Ampel.ROT: "Rot"}

        for modul in daten.warnmodule:
            note = modul.nachweis_am(daten.stichtag)
            self._signal(kasten, "Rot", ROT, f"{modul.titel}: Note {note}")

        ampel = daten.schnitt_ampel
        if ampel is None:
            self._signal(kasten, "–", GRAU, "noch keine Note")
        else:
            text = f"Schnitt {self._zwei_stellen(daten.notenschnitt)}"
            self._signal(kasten, stufen[ampel], FARBEN[ampel], text)

        ampel = daten.ects_ampel
        text = "kein Rückstand"
        if ampel != Ampel.GRUEN:
            text = f"{self._eine_stelle(daten.ects_rueckstand)} ECTS Rückstand"
        self._signal(kasten, stufen[ampel], FARBEN[ampel], text)

        if daten.stillstand:
            self._signal(kasten, "Hinweis", GELB, "Stillstand: über 2 Monate kein Modul")
        else:
            self._signal(kasten, "OK", GRUEN, "kein Stillstand")

    def _zeige_regeln(self, eltern: tk.Frame) -> None:
        """Grenzwerte als fester Text."""
        kasten = self._kasten(eltern, "Regeln")
        kasten.pack(fill="x")
        regeln = [
            "Notenschnitt: grün unter 1,8, gelb bis 2,0, rot darüber",
            "Einzelnote: schlechter als 3,0 rot",
            "Rückstand: gelb bis 10 ECTS, rot darüber",
            "Stillstand: über 2 Monate kein Modul",
        ]
        for regel in regeln:
            label = self._text(kasten, regel)
            label.configure(wraplength=290, justify="left")
            label.pack(anchor="w")

    # Bausteine, die mehrere Bereiche brauchen

    def _text(self, eltern: tk.Widget, text: str, groesse: int = 11,
              stil: str = "normal") -> tk.Label:
        """Label mit einheitlicher Schrift und Farbe."""
        schrift = ("Arial", groesse, stil)
        return tk.Label(eltern, text=text, font=schrift, bg=HINTERGRUND, fg=SCHRIFT)

    def _kasten(self, eltern: tk.Frame, titel: str) -> tk.Frame:
        """Umrandeter Bereich mit Überschrift."""
        kasten = tk.Frame(eltern, bg=HINTERGRUND, bd=1, relief="solid", padx=12, pady=8)
        self._text(kasten, titel, 13, "bold").pack(anchor="w", pady=(0, 4))
        return kasten

    def _zeige_wert(self, eltern: tk.Frame, wert: str, text: str, farbe: str) -> None:
        """Großer Wert und daneben die Ampel mit Text."""
        zeile = tk.Frame(eltern, bg=HINTERGRUND)
        zeile.pack(anchor="w", pady=(0, 6))
        self._text(zeile, wert, 22, "bold").pack(side="left", padx=(0, 15))
        ampel = self._text(zeile, f" {text} ")
        ampel.configure(bg=farbe)
        ampel.pack(side="left")

    def _signal(self, eltern: tk.Frame, stufe: str, farbe: str, text: str) -> None:
        """Eine Zeile bei den Signalen."""
        zeile = tk.Frame(eltern, bg=HINTERGRUND)
        zeile.pack(anchor="w", pady=2)
        ampel = self._text(zeile, f" {stufe} ", 11, "bold")
        ampel.configure(bg=farbe)
        ampel.pack(side="left", anchor="n")
        label = self._text(zeile, text)
        label.configure(wraplength=220, justify="left")
        label.pack(side="left", padx=(6, 0))

    def _zeichenflaeche(self, eltern: tk.Frame) -> tk.Canvas:
        """Leere Fläche für Skala und Balken."""
        flaeche = tk.Canvas(eltern, bg=HINTERGRUND, highlightthickness=0,
                            width=BREITE + 2 * RAND, height=58)
        flaeche.pack(anchor="w")
        return flaeche

    def _position(self, wert: float, von: float, bis: float) -> float:
        """Rechnet einen Wert in Pixel auf dem Balken um."""
        return RAND + (wert - von) / (bis - von) * BREITE

    def _tabelle(self, eltern: tk.Frame, zeilen: int) -> tk.Text:
        """Textfeld mit Spalten, \\t springt zur nächsten Spalte."""
        tabelle = tk.Text(eltern, width=97, height=zeilen, font=("Arial", 10), bd=0,
                          highlightthickness=0, bg=HINTERGRUND, fg=SCHRIFT, spacing1=3,
                          wrap="none", tabs=("1c", "10.8c", "11.9c", "14c", "16.4c"))
        tabelle.tag_configure("rot", background=ROT)
        return tabelle

    def _eine_stelle(self, wert: float) -> str:
        """Zahl mit Komma, z. B. 9,8."""
        return f"{wert:.1f}".replace(".", ",")

    def _zwei_stellen(self, wert: float) -> str:
        """Zahl mit Komma, z. B. 1,88."""
        return f"{wert:.2f}".replace(".", ",")

    def _datum(self, wert: date) -> str:
        return wert.strftime("%d.%m.%Y")
