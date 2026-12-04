"""Manueller Test von Löschabbruch, bestätigtem Löschen und ID-Vergabe.

Im ersten Durchlauf mit n abbrechen, im zweiten Training 2 mit y löschen."""

import workouts
exercises = [
    {"id": 1, "name": "Bench Press", "muscle_group": "Chest"},
    {"id": 2, "name": "Rudern", "muscle_group": "Back"},
]
stored = [
    {"id": 1, "exercise_id": 1, "date": "2026-11-03",
     "sets": 3, "reps": 10, "weight": 40},
    {"id": 2, "exercise_id": 2, "date": "2026-11-04",
     "sets": 3, "reps": 12, "weight": 30},
    {"id": 3, "exercise_id": 1, "date": "2026-11-05",
     "sets": 3, "reps": 10, "weight": 45},
]
print("Test 1: Abbrechen mit n")
workouts.delete_workout(exercises, stored)
print("Nachher:", len(stored), "Training(s)")
print("Test 2: Löschen mit y")
workouts.delete_workout(exercises, stored)
print("Nachher:", len(stored), "Training(s)")
for workout in stored:
    print("Übrig: Training", workout["id"], "mit Übung",
          workout["exercise_id"])
print("Übungen:", len(exercises))
print("Test 3: Keine Trainings vorhanden")
workouts.delete_workout(exercises, [])
print("Test 4: Neue ID nach dem Löschen (übrig 1 und 3, erwartet: 4)")
print("Neue ID:", workouts.next_workout_id(stored))
