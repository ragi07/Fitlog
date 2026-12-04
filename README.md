# 🏋️ FitLog – Trainingstagebuch (Konsole)

**Trainings erfassen, Fortschritte vergleichen und die Trainingswoche auswerten.**

FitLog ist unsere Python-Konsolenanwendung für das Modul Grundlagen Programmierung (FHNW, BSc BIT).
Übungen und Trainings werden lokal gespeichert und bleiben nach einem Neustart erhalten.

**Team:** Rudina, Sema, Raul und Patrick.

---

## 📝 Analyse

**Problem**

Wer regelmässig Krafttraining macht, notiert Übungen, Sätze, Wiederholungen und Gewichte oft auf Papier
oder gar nicht. Dadurch ist später unklar, ob man stärker geworden ist, welche Muskelgruppen
zu kurz kommen und ob man das eigene Wochenziel erreicht hat.

**Szenario**

Nach dem Training öffnet die trainierende Person FitLog in der Konsole, wählt die Übung aus und
erfasst Datum, Sätze, Wiederholungen und Gewicht. Später schaut sie sich die Historie, den
Fortschritt einer Übung, das Trainingsvolumen je Muskelgruppe und ihr Wochenziel an.
Am Ende der Woche exportiert sie einen Wochenbericht als CSV-Datei für Excel.

### 👤 Benutzerrolle

| Rolle | Beschreibung |
|-------|--------------|
| **Trainierende Person** | Trainiert regelmässig, erfasst ihre Trainings selbst und möchte ihren Fortschritt sehen. |

### 📖 User Stories

Alle zwölf User Stories sind umgesetzt und im Hauptmenü verbunden. Jede Person hat drei User Stories übernommen.
Die vollständigen Akzeptanzkriterien stehen als Checklisten in den verlinkten Issues; unten sind die wichtigsten zusammengefasst.

Es gelten diese Werte: Muskelgruppen `Chest`, `Back`, `Legs`, `Shoulders`, `Arms`, `Core`;
Sätze 1–20; Wiederholungen 1–100; Gewicht ab 0 kg; Wochenziel 1–7 Tage.
Übungen und Trainings haben ganze Zahlen als ID (höchste vorhandene ID + 1).

Beim ersten Start gibt es sechs Standardübungen, eine pro Muskelgruppe:

| ID | Übung | Muskelgruppe |
|---:|-------|--------------|
| 1 | Bench Press | Chest |
| 2 | Pull Up | Back |
| 3 | Squat | Legs |
| 4 | Shoulder Press | Shoulders |
| 5 | Bicep Curl | Arms |
| 6 | Plank | Core |

---

#### [US1: Übungen anzeigen](https://github.com/ragi07/Fitlog/issues/2) – Rudina (Menü 1)

**Als** trainierende Person **möchte ich** alle Übungen sortiert sehen, **damit** ich schnell die passende Übung finde.

**Akzeptanzkriterien**
- Jede Übung steht auf einer eigenen Zeile im Format `<Muskelgruppe>: <Name>`, z. B. `Chest: Bench Press`.
- Sortiert wird zuerst nach Muskelgruppe, dann nach Name.
- *Gegeben* FitLog wird zum ersten Mal gestartet, *wenn* die Übungen angezeigt werden, *dann* erscheinen die sechs Standardübungen.
- *Gegeben* es gibt keine Übungen, *dann* erscheint `No exercises available.`

---

#### [US2: Übung hinzufügen](https://github.com/ragi07/Fitlog/issues/3) – Rudina (Menü 2)

**Als** trainierende Person **möchte ich** eigene Übungen hinzufügen, **damit** ich auch Übungen erfassen kann, die nicht im Standardkatalog sind.

**Akzeptanzkriterien**
- Leerzeichen am Rand werden entfernt, mehrere Leerzeichen hintereinander werden zu einem.
- Der Name muss danach 1–60 Zeichen lang sein, sonst erscheint `Invalid exercise name.` und der Name wird erneut abgefragt.
- *Gegeben* `Bench Press` existiert, *wenn* `bench press` eingegeben wird, *dann* erscheint `Exercise already exists.` (Gross-/Kleinschreibung zählt nicht).
- Die Muskelgruppe wird mit `1`–`6` gewählt; andere Eingaben werden mit `Please choose a number from 1 to 6.` abgelehnt.
- Die neue Übung erhält die höchste vorhandene Übungs-ID + 1 und wird sofort gespeichert.

---

#### [US3: Übungen suchen](https://github.com/ragi07/Fitlog/issues/4) – Rudina (Menü 3)

**Als** trainierende Person **möchte ich** Übungen suchen, **damit** ich in einer langen Liste nicht scrollen muss.

**Akzeptanzkriterien**
- Gesucht wird in Namen und Muskelgruppen, auch mit Teilwörtern und unabhängig von Gross-/Kleinschreibung.
- *Gegeben* die Standardübungen, *wenn* `bench` gesucht wird, *dann* erscheint `Chest: Bench Press`.
- *Gegeben* nichts passt, *dann* erscheint `No matches.`
- Eine leere Suche zeigt alle Übungen an.

---

#### [US4: Training erfassen](https://github.com/ragi07/Fitlog/issues/5) – Sema (Menü 4)

**Als** trainierende Person **möchte ich** ein Training mit Datum, Übung, Sätzen, Wiederholungen und Gewicht erfassen, **damit** ich später meinen Fortschritt sehen kann.

**Akzeptanzkriterien**
- Eine leere Datumseingabe bedeutet heute.
- Die Übung wird über ihre Nummer in der angezeigten Liste gewählt.
- Erlaubt sind 1–20 Sätze, 1–100 Wiederholungen und ein Gewicht ab 0 kg (0 = Körpergewicht); Komma und Punkt sind beide erlaubt.
- Der Eintrag wird erst angelegt, wenn alle Eingaben gültig sind; danach werden alle Werte zur Kontrolle angezeigt und sofort gespeichert.
- Das neue Training erhält die höchste vorhandene Trainings-ID + 1 (leere Liste → 1).
- *Gegeben* es gibt noch keine Übung, *wenn* ein Training erfasst werden soll, *dann* erscheint der Hinweis, zuerst eine Übung hinzuzufügen (Menü 2), und nichts wird gespeichert.

---

#### [US5: Eingaben prüfen](https://github.com/ragi07/Fitlog/issues/6) – Sema (übergreifend)

**Als** trainierende Person **möchte ich**, dass falsche Eingaben abgefangen werden, **damit** das Programm nicht abstürzt und ich nur die falsche Eingabe wiederholen muss.

**Akzeptanzkriterien**
- Menüwahl: nur ganze Zahlen von `0` bis `10`; `abc`, `11` oder `-1` ergeben `Invalid input! Please enter a whole number from 0 to 10.`
- Datum: genau `YYYY-MM-DD` und ein echter Kalendertag; `2026-02-30` und `19.10.2026` werden abgelehnt.
- Gewicht: Zahl ab 0; `abc`, `-5`, `inf` und `nan` werden abgelehnt, `62,5` wird als 62.5 angenommen.
- Ja/Nein: nur `y` oder `n`; Gross-/Kleinschreibung und Leerzeichen am Rand spielen keine Rolle.
- Bei einer Fehleingabe erscheint eine Meldung und **nur diese** Eingabe wird erneut abgefragt.
- In keinem Fall bricht das Programm mit einer Python-Fehlermeldung (Traceback) ab.

---

#### [US6: Training löschen](https://github.com/ragi07/Fitlog/issues/7) – Sema (Menü 5)

**Als** trainierende Person **möchte ich** ein falsch erfasstes Training löschen, **damit** meine Auswertungen stimmen.

**Akzeptanzkriterien**
- Alle Trainings werden nummeriert angezeigt; `0` bricht ab.
- Gelöscht wird erst nach Bestätigung mit `y`; bei `n` erscheint `Cancelled. Nothing was deleted.`
- Andere Trainings und alle Übungen bleiben erhalten; die Änderung wird sofort gespeichert.
- *Gegeben* es gibt keine Trainings, *wenn* gelöscht werden soll, *dann* erscheint `No workouts to delete.`

---

#### [US7: Trainingshistorie](https://github.com/ragi07/Fitlog/issues/8) – Raul (Menü 6)

**Als** trainierende Person **möchte ich** meine Trainings chronologisch sehen, **damit** ich weiss, was ich wann trainiert habe.

**Akzeptanzkriterien**
- Mit `0: (all)` werden alle Trainings angezeigt, sonst nur die der gewählten Übung.
- Sortiert wird nach Datum; bei gleichem Datum gilt die Erfassungsreihenfolge.
- Jede Zeile hat das Format `Datum | Übung | Sätze | Wiederholungen | Gewicht kg`.
- Die gespeicherte Reihenfolge der Trainings wird dabei nicht verändert.
- *Gegeben* es gibt keine Trainings, *dann* erscheint `No workouts available.`; gibt es für die gewählte Übung keine, erscheint `No workouts for this exercise.`

---

#### [US8: Fortschritt](https://github.com/ragi07/Fitlog/issues/9) – Raul (Menü 7)

**Als** trainierende Person **möchte ich** den Gewichtsverlauf einer Übung sehen, **damit** ich erkenne, ob ich stärker werde.

**Akzeptanzkriterien**
- Angezeigt werden erstes, letztes und bestes Gewicht sowie die Veränderung in kg.
- *Gegeben* das Gewicht steigt von 50 kg auf 55 kg, *wenn* der Fortschritt angezeigt wird, *dann* erscheint `Progress: +5 kg`.
- *Gegeben* es gibt weniger als zwei Einträge der Übung (auch null Einträge), *dann* erscheint `Not enough entries (at least 2 needed).`

---

#### [US9: Trainingsvolumen](https://github.com/ragi07/Fitlog/issues/10) – Raul (Menü 8)

**Als** trainierende Person **möchte ich** das Volumen je Muskelgruppe sehen, **damit** ich erkenne, welche Muskelgruppen ich vernachlässige.

**Akzeptanzkriterien**
- Volumen = Sätze × Wiederholungen × Gewicht; die Gruppen werden nach Volumen absteigend angezeigt.
- *Gegeben* ein Training Bench Press mit 3 Sätzen × 10 Wiederholungen × 50 kg, *dann* erscheint `Chest: 1500`.
- *Gegeben* zusätzlich ein Training Squat mit 4 × 8 × 60 kg (= 1920), *dann* steht `Legs: 1920` vor `Chest: 1500`.
- Körpergewichtsübungen mit 0 kg ergeben Volumen 0.

---

#### [US10: Daten speichern und laden](https://github.com/ragi07/Fitlog/issues/11) – Patrick (übergreifend)

**Als** trainierende Person **möchte ich**, dass meine Daten gespeichert werden, **damit** sie nach einem Neustart noch da sind.

**Akzeptanzkriterien**
- Hinzufügen, Erfassen, Löschen und Zieländerungen werden sofort in `data/fitlog.json` gespeichert (`Changes saved.`).
- *Gegeben* das Schreiben schlägt fehl, *dann* wird die Änderung zurückgenommen (`Change cancelled. Previous data restored.`) und die bisherige Datei bleibt erhalten.
- *Gegeben* die Datei existiert nicht, *wenn* FitLog startet, *dann* werden die sechs Standardübungen, eine leere Trainingsliste und das Wochenziel 3 angelegt.
- *Gegeben* die Datei ist beschädigt (z. B. fehlendes Feld, unbekannte Übungs-ID, `sets` = 25), *wenn* FitLog startet, *dann* erscheint eine Fehlermeldung, das Programm stoppt und die Datei wird nicht überschrieben.

---

#### [US11: Wochenziel und Serie](https://github.com/ragi07/Fitlog/issues/12) – Patrick (Menü 9)

**Als** trainierende Person **möchte ich** ein Wochenziel setzen und meine Serie sehen, **damit** ich motiviert bleibe.

**Akzeptanzkriterien**
- Angezeigt werden `Training days this week: <Tage> of <Ziel>` und `Streak: <n> week(s) in a row`.
- Gezählt werden verschiedene Trainingstage von Montag bis Sonntag; zwei Trainings am selben Tag zählen als ein Tag.
- *Gegeben* das Ziel ist 3 und diese Woche gibt es zwei Trainings am Montag und eines am Mittwoch, *wenn* der Wochenstand angezeigt wird, *dann* erscheint `Training days this week: 2 of 3`.
- Die Serie zählt abgeschlossene Wochen ab der Vorwoche; eine Zieländerung wirkt auch auf die bisherige Serie.
- Das neue Ziel (1–7) wird erst nach Bestätigung mit `y` übernommen und sofort gespeichert.
- *Gegeben* ein neues Ziel wird eingegeben, *wenn* `0` oder `8` eingegeben wird, *dann* erscheint `Invalid input! Please enter a whole number from 1 to 7.` und das Ziel wird erneut abgefragt.

---

#### [US12: Wochenbericht](https://github.com/ragi07/Fitlog/issues/13) – Patrick (Menü 10)

**Als** trainierende Person **möchte ich** meine Trainingswoche als CSV exportieren, **damit** ich sie in Excel ansehen kann.

**Akzeptanzkriterien**
- Die Datei heisst `reports/weekly_report_YYYY_CWxx.csv`, z. B. `weekly_report_2026_CW48.csv`.
- Spalten: `date;exercise;muscle_group;sets;reps;weight;volume` (Semikolon, UTF-8 mit BOM für Excel).
- Ein erneuter Export ersetzt den Bericht derselben Woche.
- Nach dem Export erscheinen Trainingstage, Gesamtvolumen und ob das Wochenziel erreicht ist.
- *Gegeben* es gibt diese Woche keine Trainings, *dann* enthält die Datei nur die Kopfzeile.
- *Gegeben* die Datei ist in Excel geöffnet und kann nicht geschrieben werden, *dann* erscheint `Could not write the report. Is the file open in Excel?`

---

**Use Cases:**
- Übungen anzeigen, hinzufügen und suchen
- Training erfassen und löschen
- Historie, Fortschritt und Volumen anzeigen
- Wochenziel und Serie anzeigen
- Daten speichern und laden (`data/fitlog.json`)
- Wochenbericht exportieren (`reports/weekly_report_YYYY_CWxx.csv`)

---

## ✅ Projektanforderungen

Jede Anwendung muss die folgenden drei Kriterien erfüllen (siehe Projektrichtlinien auf Moodle):

1. Interaktive Anwendung (Konsoleneingabe)
2. Datenvalidierung (Eingaben prüfen)
3. Dateiverarbeitung (lesen/schreiben)

---

### 1. Interaktive Anwendung (Konsoleneingabe)

Die Bedienung läuft über ein Hauptmenü in der Konsole (Optionen `1` bis `10`, `0` beendet das Programm mit `Goodbye!`).
Nach jeder Aktion bleibt das Ergebnis bis zum Drücken von Enter sichtbar.
Die trainierende Person kann:
- Übungen anzeigen, hinzufügen und suchen
- Trainings erfassen und löschen
- Historie, Fortschritt und Volumen anzeigen
- Wochenziel und Serie ansehen und einen CSV-Bericht exportieren

---

### 2. Datenvalidierung

**Benutzereingaben** werden in `validation.py` geprüft. Jede Prüffunktion fragt so lange nach, bis die Eingabe gültig ist.

- **Ganze Zahlen in einem Bereich** (Menüwahl, Übungsnummer, Sätze, Wiederholungen, Wochenziel):
  ```python
  try:
      number = int(text)
  except ValueError:
      print(f"Invalid input! Please enter a whole number "
            f"from {min_value} to {max_value}.")
      continue
  if number < min_value or number > max_value:
      ...
  ```
- **Gewicht:** Komma wird in Punkt umgewandelt; Text, negative Zahlen, `inf` und `nan` werden abgelehnt.
  ```python
  text = input(prompt).strip().replace(",", ".")
  ...
  if not math.isfinite(weight):
      ...
  if weight < 0:
      ...
  ```
- **Datum:** Form `YYYY-MM-DD` und echter Kalendertag.
  ```python
  if len(text) != 10 or text[4] != "-" or text[7] != "-":
      return False
  try:
      datetime.date.fromisoformat(text)
  except ValueError:
      return False
  ```
- **Übungsname:** `clean_exercise_name` in `exercises.py` bereinigt den Namen und prüft die Länge 1–60; `exercise_exists` verhindert Duplikate.

**Gespeicherte Daten** werden beim Laden und vor dem Schreiben in `storage.py` geprüft: Sind alle Felder vorhanden, haben sie den richtigen Typ und gibt es die Übung zu jedem Training wirklich?

```python
for key in ["format", "exercises", "workouts", "weekly_goal"]:
    if key not in data:
        raise ValueError("missing field: " + key)
...
if not is_int(workout.get("exercise_id")) or workout["exercise_id"] not in exercise_ids:
    raise ValueError("workout refers to an unknown exercise")
```

Diese Prüfungen verhindern Abstürze und sorgen dafür, dass nur gültige Daten gespeichert werden.

---

### 3. Dateiverarbeitung

Die Anwendung liest und schreibt Daten in Dateien:

- **Lesen und Schreiben:** `data/fitlog.json` enthält Übungen, Trainings und das Wochenziel. Die IDs sind ganze Zahlen; ein Training verweist über `exercise_id` auf seine Übung.
  ```json
  {
    "format": "fitlog-v1",
    "exercises": [{"id": 1, "name": "Bench Press", "muscle_group": "Chest"}],
    "workouts": [{"id": 1, "exercise_id": 1, "date": "2026-11-02", "sets": 3, "reps": 10, "weight": 40}],
    "weekly_goal": 3
  }
  ```
  Gespeichert wird zuerst in eine temporäre Datei; erst wenn das klappt, wird die alte Datei ersetzt.
  `storage.py` behandelt Speicherfehler für Übungen, Trainings und Wochenziele gemeinsam.
  Schlägt das Speichern fehl, wird der vorherige Datenbestand im Arbeitsspeicher wiederhergestellt.
- **Ausgabe:** `reports/weekly_report_YYYY_CWxx.csv` – Wochenbericht für Excel.
  ```text
  date;exercise;muscle_group;sets;reps;weight;volume
  2026-11-24;Bench Press;Chest;3;10;50.0;1500.0
  ```

Das vollständige Datenmodell steht in [docs/datenmodell.md](docs/datenmodell.md).

---

## ⚙️ Umsetzung

### Technologie
- Python 3
- Keine externen Bibliotheken

### 📂 Aufbau des Repositorys

```text
Fitlog/
├── main.py              # Hauptmenü, verbindet alle Funktionen mit dem gemeinsamen Datenbestand
├── exercises.py         # Übungskatalog, Hinzufügen und Suche (US1–US3)
├── workouts.py          # Training erfassen und löschen (US4, US6)
├── validation.py        # gemeinsame Eingabeprüfung (US5)
├── analytics.py         # Historie, Fortschritt und Volumen (US7–US9)
├── storage.py           # JSON-Datei laden/speichern, Datenprüfung, ID-Vergabe (US10)
├── goals.py             # Wochenziel und Serie (US11)
├── report.py            # CSV-Wochenbericht (US12)
├── manual_test_us4.py   # manuelle Tests mit Eingaben im Terminal (US4–US6)
├── manual_test_us5.py
├── manual_test_us6.py
├── tests/               # automatische Tests (unittest)
├── examples/            # Beispieldaten (fitlog.sample.json)
├── docs/                # Datenmodell, User Stories, Testprotokoll
├── data/                # persönliche Daten (nicht im Repository)
├── reports/             # erzeugte Berichte (nicht im Repository)
└── README.md
```

### Funktionen und was sie machen

#### `main.py` (Raul)

| Funktion | Was sie macht |
|----------|---------------|
| `show_menu()` | Zeigt die Menüpunkte `0` bis `10` an. |
| `main(data=None)` | Lädt die Daten, zeigt das Menü in einer Schleife und ruft je nach Wahl die passende Funktion auf. |

#### `exercises.py` (Rudina)

| Funktion | Was sie macht |
|----------|---------------|
| `show_exercises(exercises)` | Zeigt alle Übungen sortiert nach Muskelgruppe und Name an (US1). |
| `sort_key(exercise)` | Liefert Muskelgruppe und Name als Sortierschlüssel. |
| `clean_exercise_name(name)` | Entfernt überflüssige Leerzeichen; gibt `None` zurück, wenn der Name nicht 1–60 Zeichen lang ist. |
| `exercise_exists(exercises, name)` | Prüft, ob es den Namen schon gibt (ohne Gross-/Kleinschreibung). |
| `add_exercise(exercises)` | Fragt Name und Muskelgruppe ab und hängt eine neue Übung mit neuer ID an (US2). |
| `search_exercises(exercises)` | Sucht einen Begriff in Namen und Muskelgruppen und zeigt die Treffer an (US3). |

#### `validation.py` (Sema)

| Funktion | Was sie macht |
|----------|---------------|
| `read_int(prompt, min_value, max_value)` | Fragt eine ganze Zahl im erlaubten Bereich ab und wiederholt die Frage bei Fehlern. |
| `read_menu_choice()` | Fragt die Menüwahl `0` bis `10` ab (nutzt `read_int`). |
| `read_weight(prompt)` | Fragt ein Gewicht ab 0 kg ab; Komma und Punkt erlaubt. |
| `is_valid_date(text)` | Gibt `True` zurück, wenn der Text ein echtes Datum im Format `YYYY-MM-DD` ist. |
| `read_date(prompt)` | Fragt ein Datum ab; leere Eingabe = heute. |
| `read_yes_no(prompt)` | Fragt `y`/`n` ab und gibt `True` oder `False` zurück. |

#### `workouts.py` (Sema)

| Funktion | Was sie macht |
|----------|---------------|
| `next_workout_id(workouts)` | Gibt die nächste freie Trainings-ID zurück (höchste ID + 1, leere Liste → 1). |
| `show_exercise_choices(exercises)` | Zeigt alle Übungen nummeriert ab 1 an. |
| `log_workout(exercises, workouts)` | Fragt alle Werte ab und hängt genau ein gültiges Training an (US4). |
| `find_exercise(exercises, exercise_id)` | Sucht eine Übung über ihre ID; gibt `None` zurück, wenn es sie nicht gibt. |
| `format_workout(workout, exercises)` | Macht aus einem Training eine lesbare Zeile. |
| `delete_workout(exercises, workouts)` | Zeigt alle Trainings an und löscht nach Bestätigung genau eines (US6). |

#### `analytics.py` (Raul)

| Funktion | Was sie macht |
|----------|---------------|
| `workout_date(workout)` | Liefert das Datum eines Trainings als Sortierschlüssel. |
| `get_history(workouts, exercise_id=None)` | Gibt die passenden Trainings nach Datum sortiert zurück, ohne die gespeicherte Liste zu ändern. |
| `select_exercise(exercises, allow_all=False)` | Lässt eine Übung wählen; `0` bedeutet „alle“ bzw. Abbrechen. |
| `show_history(exercises, workouts)` | Zeigt die Historie, optional gefiltert nach einer Übung (US7). |
| `get_progress(workouts, exercise_id)` | Berechnet erstes, letztes und bestes Gewicht sowie die Veränderung; `None` bei weniger als 2 Einträgen. |
| `show_progress(exercises, workouts)` | Zeigt den Fortschritt einer gewählten Übung an (US8). |
| `volume_total(group_volume)` | Liefert das Volumen einer Gruppe als Sortierschlüssel. |
| `get_volume_by_muscle_group(exercises, workouts)` | Summiert Sätze × Wiederholungen × Gewicht je Muskelgruppe, absteigend sortiert. |
| `show_volume(exercises, workouts)` | Zeigt das Volumen je Muskelgruppe an (US9). |

#### `storage.py` (Patrick)

| Funktion | Was sie macht |
|----------|---------------|
| `save_data(data, previous_data=None)` | Prüft und schreibt die Daten über eine temporäre Datei; stellt bei Fehlern den übergebenen Vorzustand wieder her. Gibt `True` bei Erfolg und `False` bei einem Fehler zurück. |
| `load_data()` | Lädt und prüft die Daten; legt beim ersten Start die Startdaten an. Gibt bei Dateizugriffsfehlern `None` zurück; beschädigte Daten führen zum Programmabbruch. |
| `check_data(data)` | Prüft die Hauptfelder `format`, `exercises`, `workouts` und `weekly_goal`. |
| `check_exercises(exercises)` | Prüft jede Übung (ID, Name, Muskelgruppe) und gibt die Liste der Übungs-IDs zurück. |
| `check_workouts(workouts, exercise_ids)` | Prüft jedes Training, auch ob die Übung existiert. |
| `is_int(value)` / `is_number(value)` | Prüfen, ob ein Wert eine ganze Zahl bzw. eine Zahl ist (`True`/`False` zählen nicht). |
| `is_valid_date(text)` | Prüft ein gespeichertes Datum im Format `YYYY-MM-DD`. |
| `next_id(items)` | Vergibt die nächste Übungs-ID (höchste ID + 1, leere Liste → 1). |

#### `goals.py` (Patrick)

| Funktion | Was sie macht |
|----------|---------------|
| `week_start(day)` | Gibt den Montag der Woche zurück. |
| `count_training_days(workouts, monday)` | Zählt die verschiedenen Trainingstage von Montag bis Sonntag. |
| `count_streak(workouts, goal)` | Zählt, wie viele Wochen in Folge (ab der Vorwoche) das Ziel erreicht wurde. |
| `weekly_goal_menu(workouts, goal)` | Zeigt Wochenstand und Serie an und gibt das bestätigte Ziel zurück (US11). `main.py` veranlasst die Speicherung. |

#### `report.py` (Patrick)

| Funktion | Was sie macht |
|----------|---------------|
| `make_safe(text)` | Setzt ein `'` vor Text, den Excel sonst als Formel ausführen würde. |
| `find_exercise(exercises, exercise_id)` | Sucht eine Übung über ihre ID. |
| `export_weekly_report(exercises, workouts, goal, today=None)` | Schreibt die Trainings der aktuellen Woche als CSV und zeigt eine Zusammenfassung an (US12). |

### Starten

Python 3 genügt. Es müssen keine zusätzlichen Pakete installiert werden.

1. Repository herunterladen oder klonen.
2. Terminal im Projektordner öffnen.
3. Programm starten:

   ```bash
   python main.py
   ```

Unter Windows funktioniert auch `py main.py`, unter Linux/macOS `python3 main.py`.

### Verwendete Bibliotheken

Alle gehören zur Standardbibliothek von Python, es muss nichts installiert werden.

- `datetime`: Datum prüfen, heutiges Datum, Wochenbeginn und Kalenderwoche bestimmen.
- `math`: `math.isfinite` erkennt ungültige Gewichte wie `inf` oder `nan`.
- `json`: Daten in `data/fitlog.json` lesen und schreiben.
- `csv`: Wochenbericht als CSV-Datei schreiben.
- `os`: Ordner anlegen, prüfen ob die Datendatei existiert, temporäre Datei ersetzen.
- `copy` (`deepcopy`): Kopie des Datenbestands, damit eine Änderung bei einem Speicherfehler zurückgenommen werden kann.

---

## 🧪 Tests

```bash
python -m unittest discover -s tests -v
```

**76 automatische Tests bestanden** (zuletzt geprüft am 4. Dezember 2026).
Geprüft werden unter anderem Berechnungen, Fehleingaben, Speicherfehler und
der vollständige Menüablauf mit einem echten Programmneustart.
Dateitests verwenden temporäre Ordner und erfundene Daten.

Die zusätzlichen Testdateien `manual_test_us4.py`, `manual_test_us5.py`
und `manual_test_us6.py` lassen sich einzeln starten und erwarten Eingaben im Terminal.
Details stehen im [Testprotokoll](docs/testprotokoll.md).

### Beispielablauf für die Vorstellung

1. Eine neue Übung anlegen und über die Suche finden.
2. Zwei Trainings derselben Übung erfassen, dabei einmal absichtlich eine falsche Eingabe machen.
3. Historie, Fortschritt und Volumen anzeigen.
4. Wochenziel ansehen und einen CSV-Bericht exportieren.
5. Ein Training mit Bestätigung löschen.
6. FitLog beenden und neu starten: Die verbleibenden Daten sind weiterhin vorhanden.

### Beispieldaten

FitLog zuerst starten und mit `0` beenden. Danach `examples/fitlog.sample.json` nach `data/fitlog.json` kopieren.
Eigene Daten vorher sichern. Die Beispieldatei enthält ältere Trainings;
für einen gefüllten aktuellen Wochenbericht neue Trainings mit heutigem Datum erfassen.

---

## 👥 Team und Beiträge

| Name | Beitrag |
|------|---------|
| Rudina | US1–US3: Übungen anzeigen, hinzufügen und suchen (`exercises.py`) |
| Sema | US4–US6: Training erfassen, Eingabeprüfung, Training löschen (`workouts.py`, `validation.py`) |
| Raul | US7–US9: Historie, Fortschritt, Volumen (`analytics.py`); Koordination und Menüintegration (`main.py`) |
| Patrick | US10–US12: Speichern/Laden, Wochenziel und Serie, Wochenbericht (`storage.py`, `goals.py`, `report.py`) |

## 🤝 Zusammenarbeit

- Jede User Story ist ein GitHub-Issue (#2 bis #13) mit Akzeptanzkriterien als Checkliste.
- Die Beiträge wurden über Branches, Pull Requests und Reviews zusammengeführt.
- Änderungen am gemeinsamen Datenmodell werden in [docs/datenmodell.md](docs/datenmodell.md) festgehalten.

## 📚 Dokumentation

- [Datenmodell](docs/datenmodell.md)
- [User Stories und Zuständigkeiten](docs/user_stories.md)
- [Testprotokoll](docs/testprotokoll.md)

## 📝 Lizenz

Dieses Projekt dient ausschliesslich **Ausbildungszwecken** im Modul Grundlagen Programmierung (Programming Foundations) an der FHNW.

