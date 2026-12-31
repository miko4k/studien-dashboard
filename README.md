Das Studien-Dashboard ist ein Prototyp in Python und entstand im Portfolio des Kurses
Objektorientierte und funktionale Programmierung mit Python an der IU.

Es überwacht zwei Ziele: einen Notenschnitt von 2,0 oder besser und den Abschluss in drei Jahren.
Außerdem warnt es bei Noten schlechter als 3,0 und wenn über zwei Monate kein Modul abgeschlossen wurde.

Zum Starten braucht man Python 3.10 oder neuer mit tkinter, weitere Pakete sind nicht nötig.
Das Projekt auf GitHub über Code und Download ZIP herunterladen, entpacken und in dem Ordner ein Terminal öffnen.
Unter Windows startet das Programm mit py dashboard_app.py und unter macOS mit python3 dashboard_app.py.
Mit Miniconda unter Windows den Anaconda Prompt öffnen, in den Ordner wechseln und python dashboard_app.py eingeben.

Die Daten stehen in beispiel.json, sind erfunden und zeigen den Stand vom 30.11.2027.
Eigene Daten trägt man direkt in diese Datei ein, nach dem gleichen Muster wie die Beispiele.
Bei einem offenen Modul steht als leistungsnachweis null, Noten schreibt man mit Punkt und das Datum wie 2026-12-15.
Als Prüfungsform gehen Klausur, Hausarbeit, Fallstudie, Portfolio und Projektbericht.

Für eigene Daten muss in dashboard_app.py beim Stichtag date.today() stehen.
Die Farbskala und die angezeigten Regeln passen nur zum Ziel 2,0.
