# Gemeinsame Datenstruktur für FitLog

Stand: implementierte Datenstruktur auf main, 23. November 2026.
Die Datei „FitLog - User Stories.docx“ ist die fachliche Grundlage.

## Überblick

Patrick speichert den gesamten Bestand in `data/fitlog.json`.
Im laufenden Python-Programm wird dieselbe Struktur als Dictionary mit
Listen und weiteren Dictionaries verwendet. Jedes Training verweist
über `exercise_id` auf eine Übung.

| Feld im Gesamtbestand | JSON-Typ | Bedeutung |
| --- | --- | --- |
| `format` | string | Feste Formatkennung `fitlog-v1` |
| `exercises` | array | Liste der Übungen |
| `workouts` | array | Liste der Trainingseinträge in Erfassungsreihenfolge |
| `weekly_goal` | integer | Wochenziel von 1 bis 7 Trainingstagen, Vorgabe 3 |

Ein vollständiges Beispiel mit erfundenen Daten steht in
[examples/fitlog.sample.json](../examples/fitlog.sample.json).
Es wird nicht automatisch als persönlicher Datenbestand geladen.

## Übung

| Feld | JSON-Typ | Regel | Verwendet von |
| --- | --- | --- | --- |
| `id` | integer | Positive ganze Zahl, innerhalb der Übungen eindeutig und stabil | Alle Bereiche |
| `name` | string | Nach Bereinigung 1 bis 60 Zeichen; Namen ohne Beachtung der Gross-/Kleinschreibung eindeutig | Rudina; Anzeige und Export |
| `muscle_group` | string | Genau einer der sechs Werte unten | Rudina; Raul US9; Patrick US12 |

Zulässige Muskelgruppen: `Chest`, `Back`, `Legs`, `Shoulders`,
`Arms`, `Core`. Jede Übung gehört genau einer Hauptmuskelgruppe an.

Führende und folgende Leerzeichen im Namen werden entfernt;
mehrere aufeinanderfolgende Leerzeichen werden zu einem.
Die ID wird beim Anlegen einmal vergeben: höchste vorhandene ID + 1,
bei einer leeren Liste 1. Die Listenreihenfolge und sichtbare
Auswahlposition bestimmen die ID nicht. Vorhandene IDs bleiben beim
Sortieren und Laden unverändert. Übungen und Trainings verwenden
jeweils ihren eigenen ID-Bereich. Diese numerische Variante passt
zu den bereits vorhandenen Startübungen.

Beim ersten Start werden sechs Übungen angelegt, eine pro Muskelgruppe.
Der Startkatalog ist in `exercises.py` als `DEFAULT_EXERCISES` festgelegt.

## Trainingseintrag

| Feld | JSON-Typ | Regel | Verwendet von |
| --- | --- | --- | --- |
| `id` | integer | Positive ganze Zahl, innerhalb der Einträge eindeutig und stabil | Sema US6 |
| `exercise_id` | integer | Verweist auf eine vorhandene Übung | Sema; Raul; Patrick |
| `date` | string | Gültiges Kalenderdatum als `YYYY-MM-DD` | Historie; Fortschritt; Woche |
| `sets` | integer | 1 bis 20 | Volumenberechnung |
| `reps` | integer | 1 bis 100; Wiederholungen pro Satz | Volumenberechnung |
| `weight` | number | Endliche Zahl ab 0, in kg; 0 für Körpergewichtsübungen | Fortschritt und Volumen |

Ein Trainingseintrag beschreibt eine Übung mit einer Anzahl gleichartiger
Sätze an einem Datum. Drei Sätze sind ein Eintrag, kein einzelner Eintrag
pro Satz. Unterschiedliche Gewichte können als getrennte Einträge
erfasst werden. Neue Einträge werden an die Liste angehängt.

Leere Datumseingabe bedeutet heute; gespeichert wird das konkrete Datum.
Bei der Eingabe des Gewichts werden Punkt und Komma akzeptiert.
In JSON steht das Gewicht als Zahl mit einem Punkt als Dezimaltrenner.
`NaN`, Unendlich und negative Gewichte sind ungültig.

Übungsname und Muskelgruppe werden über `exercise_id` nachgeschlagen.
Sie werden nicht zusätzlich im Training gespeichert.
Die sichtbare Nummer in einem Menü ist nur eine Auswahlhilfe.
Beim Löschen wird der ausgewählte Listeneintrag entfernt. Die nächste ID wird
wieder aus der höchsten noch vorhandenen ID berechnet.

## Berechnete Werte

Volumen, Fortschritt, Wochenbericht und Serie werden aus dem Bestand
berechnet und nicht als zweite Kopie dauerhaft gespeichert.

- US7: Historie nach Datum aufsteigend anzeigen; nach Übung optional filtern.
  Für die Anzeige eine sortierte Kopie verwenden; Speicherreihenfolge erhalten.
- US8: Nur die ausgewählte Übung auswerten. Bestes Gewicht ist das Maximum;
  erstes und letztes Gewicht stammen aus der chronologisch sortierten
  Folge. Fortschritt ist letztes minus erstes Gewicht, mit Vorzeichen.
  Bei weniger als zwei Einträgen die vorgegebene Meldung anzeigen.
- US9: Pro Eintrag `sets * reps * weight` rechnen und nach Muskelgruppe
  summieren; absteigend anzeigen. Gewicht 0 ergibt Volumen 0.
- US11: Mehrere Einträge am gleichen Datum zählen zusammen als ein
  Trainingstag. Eine Woche läuft Montag bis Sonntag.
- US12: Den aktuellen Wochenbericht aus den Einträgen ableiten.

## Umgesetzte Detailentscheidungen

1. Bei gleichem Datum bleibt für US8 die Erfassungsreihenfolge erhalten.
   Der erste und letzte Eintrag sind damit auch bei mehreren Einträgen
   an einem Tag eindeutig. Es wird kein Tagesmaximum als Ersatz für
   den ersten oder letzten Eintrag verwendet.
2. `weekly_goal` ist eine globale Zielzahl, wie in den aktuellen Stories
   beschrieben. Die Serie prüft abgeschlossene Wochen
   rückwärts ab der letzten Woche gegen diesen aktuellen Zielwert;
   bei der ersten verfehlten Woche endet die Serie. Eine Zieländerung
   wirkt dadurch auch auf die angezeigte historische Serie.
3. Das Handbuch zeigt teilweise `muscle` und historische
   `weekly_goals`. Die Anwendung verwendet einheitlich
   `muscle_group` und `weekly_goal`. Bei einer späteren Entscheidung
   für historische Ziele müssen Format und US11 gemeinsam angepasst werden.
4. Für US8 gelten die aktuellen Word-Kriterien: bestes, erstes und letztes
   Gewicht. Die abweichende Tagesvergleichslogik im Handbuch ist
   keine zusätzliche Anforderung.

## Speichern und Laden

Verantwortlich: Patrick, US10.

- Dateipfad: `data/fitlog.json`; Textkodierung UTF-8.
- Beim echten ersten Start: sechs Startübungen, leere Trainingsliste,
  Ziel 3 und Formatkennung erzeugen und speichern.
- Beim Laden Top-Level-Felder, Datentypen, Wertebereiche,
  Eindeutigkeit der IDs, Übungsreferenzen, Namenslänge und eindeutige Namen
  und die sechs zulässigen Muskelgruppen prüfen.
- Fehlerhafte vorhandene Dateien nicht überschreiben oder durch
  leere Daten ersetzen. Fehlermeldung ausgeben und Programm stoppen.
- Das Menü prüft Eingaben vor der Änderung und speichert Änderungen unmittelbar.
  Bei Schreibfehlern bleibt die bisherige gespeicherte Datei erhalten.
  Dazu wird eine temporäre Datei im gleichen Ordner geschrieben
  und die Zieldatei erst nach erfolgreichem Schreiben atomar ersetzt.
- Bei einem fehlgeschlagenen Speichervorgang wird die Änderung im
  Arbeitsspeicher zurückgenommen und eine Fehlermeldung ausgegeben.
- Beim Schreiben bleiben Umlaute durch `ensure_ascii=False` erhalten.
  Nicht endliche Gewichte werden bei der Eingabe, beim Laden und vor dem
  Schreiben abgelehnt. `save_data()` prüft auch Schlüssel und Übungsreferenzen.

## CSV-Export

Verantwortlich: Patrick, US12.

Pfad: `reports/weekly_report_YYYY_CWxx.csv`.
Für Jahreszahl und Kalenderwoche die zusammengehörigen ISO-Wochenwerte
verwenden, damit der Jahreswechsel korrekt ist.

Spalten in dieser Reihenfolge:

`date;exercise;muscle_group;sets;reps;weight;volume`

Eine Zeile pro Trainingseintrag der laufenden Woche.
`exercise` und `muscle_group` über die Übungsreferenz auflösen;
`volume` beim Export berechnen.
Der Export verwendet UTF-8 mit BOM für Excel.
Textfelder mit führendem `=`, `+`, `-` oder `@` durch ein
vorangestelltes Apostroph entschärfen. Diese Exportdarstellung
verändert die gespeicherten Trainingsdaten nicht.

## Zusammenarbeit an den Schnittstellen

| Person | Eigener Bereich | Gemeinsame Abstimmung |
| --- | --- | --- |
| Rudina | `exercises`: anzeigen, ergänzen, suchen | IDs und Muskelgruppen mit Sema, Raul und Patrick |
| Sema | `workouts`: erfassen, prüfen, löschen | Übungsreferenzen und Speichern mit Rudina und Patrick |
| Raul | Historie, Fortschritt, Gruppenvolumen | Unveränderte Speicherreihenfolge; lesender Zugriff auf Übungen und Trainings |
| Patrick | Laden/Speichern, Ziel, Export | Formatprüfung und Speicherfehler mit allen Bereichen |

`storage.py` stellt `load_data()` und `save_data(data, previous_data=None)` bereit.
`load_data()` liefert den geprüften Bestand oder bei Dateizugriffsfehlern `None`.
Fehlerhafte vorhandene Daten führen weiterhin zum Programmabbruch.
`save_data()` liefert bei Erfolg `True`, bei einem Fehler `False`.
Mit übergebenem Vorzustand stellt es bei Fehlern den bisherigen Bestand wieder her.
Unveränderte Daten werden nicht erneut geschrieben.

`main.py` lädt den Bestand und ruft für Änderungen aus den Menüpunkten 2, 4, 5
und 9 denselben Speichervorgang auf. `goals.py` gibt das bestätigte Wochenziel
zurück und schreibt selbst keine Datei mehr.

Fachfunktionen erhalten nur die benötigten Listen und Werte als Parameter:

| Funktion | Parameter |
| --- | --- |
| `show_history`, `show_progress`, `show_volume` | `exercises, workouts` |
| `weekly_goal_menu` | `workouts, goal` |
| `export_weekly_report` | `exercises, workouts, goal, today=None` |

Sie lesen nicht jeweils eigene Dateikopien ein. Die lokalen Variablen
`exercises` und `workouts` werden bei jedem Menüdurchlauf aus `data` gelesen,
damit sie auch nach einer zurückgenommenen Änderung auf die aktuellen Listen zeigen.

Die zwölf Aufgaben sind in [user_stories.md](user_stories.md) verlinkt.

