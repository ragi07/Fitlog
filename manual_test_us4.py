"""Manueller Test der Trainingserfassung und ID-Vergabe.

Zuerst ungültige Werte und danach gültige Eingaben ausprobieren."""

import workouts
exercises = [
    {"id": 1, "name": "Bench Press", "muscle_group": "Chest"},
    {"id": 2, "name": "Squat", "muscle_group": "Legs"},
    {"id": 3, "name": "Crunch", "muscle_group": "Core"},
]
# Ein vorhandener Eintrag macht die erwartete nächste ID zwei.
stored = [
    {"id": 1, "exercise_id": 1, "date": "2026-11-04",
     "sets": 3, "reps": 10, "weight": 40},
]
print("Test 1: Training erfassen")
print("Vorher:", len(stored), "Training(s)")
workouts.log_workout(exercises, stored)
print("Nachher:", len(stored), "Training(s)")
print("Neuer Eintrag:", stored[-1])
print("Test 2: Keine Übungen vorhanden")
workouts.log_workout([], [])
print("Test 3: Vorhandene IDs 3, 1, 2 (erwartet: 4)")
# Für die ID-Prüfung reichen Dictionaries mit dem Feld id.
print("Neue ID:", workouts.next_workout_id([{"id": 3}, {"id": 1}, {"id": 2}]))
print("Test 4: Nach dem Löschen von ID 2, übrig 3 und 1 (erwartet: 4)")
print("Neue ID:", workouts.next_workout_id([{"id": 3}, {"id": 1}]))
print("Test 5: Leere Liste (erwartet: 1)")
print("Neue ID:", workouts.next_workout_id([]))
