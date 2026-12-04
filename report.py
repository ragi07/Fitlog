"""Export der aktuellen Trainingswoche als CSV-Datei für Excel."""

import csv
import datetime
import os

from goals import week_start, count_training_days


REPORT_FOLDER = "reports"

HEADER = ["date", "exercise", "muscle_group", "sets", "reps",
          "weight", "volume"]


def make_safe(text):
    """Schütze Textfelder davor, in Excel als Formel gelesen zu werden."""
    if text.startswith(("=", "+", "-", "@")):
        return "'" + text
    return text


def find_exercise(exercises, exercise_id):
    """Gib die Übung mit der gesuchten ID zurück, sonst None."""
    for exercise in exercises:
        if exercise["id"] == exercise_id:
            return exercise
    return None


def export_weekly_report(exercises, workouts, goal, today=None):
    """Exportiere die Trainingswoche und zeige ihre Zusammenfassung."""

    # Ein vorgegebenes Datum ermöglicht Tests unabhängig vom heutigen Tag.
    if today is None:
        today = datetime.date.today()
    monday = week_start(today)
    sunday = monday + datetime.timedelta(days=6)


    # ISO-Jahr und ISO-Woche bleiben auch über den Jahreswechsel passend.
    year, week, weekday = today.isocalendar()
    path = f"{REPORT_FOLDER}/weekly_report_{year}_CW{week:02d}.csv"


    rows = []
    total_volume = 0
    for workout in workouts:
        day = datetime.date.fromisoformat(workout["date"])
        if monday <= day <= sunday:
            exercise = find_exercise(exercises, workout["exercise_id"])
            volume = workout["sets"] * workout["reps"] * workout["weight"]
            total_volume += volume
            rows.append([
                workout["date"],
                make_safe(exercise["name"]),
                make_safe(exercise["muscle_group"]),
                workout["sets"],
                workout["reps"],
                workout["weight"],
                volume,
            ])

    try:
        os.makedirs(REPORT_FOLDER, exist_ok=True)


        # Mit BOM für Excel; ersetze den Bericht derselben Woche.
        with open(path, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(HEADER)
            writer.writerows(rows)
    except OSError:
        print("Could not write the report. Is the file open in Excel?")
        return None

    if len(rows) == 0:
        print("No workouts this week. The file only contains the header row.")


    training_days = count_training_days(workouts, monday)
    print(f"Report saved: {path}")
    print(f"Training days: {training_days}")
    print(f"Total volume: {total_volume} kg")
    if training_days >= goal:
        print(f"Weekly goal ({goal} days): reached")
    else:
        print(f"Weekly goal ({goal} days): not reached")
    return path

