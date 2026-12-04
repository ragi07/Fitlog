"""Erfassung und bestätigtes Löschen von Trainingseinträgen."""

import validation

MIN_SETS = 1
MAX_SETS = 20
MIN_REPS = 1
MAX_REPS = 100


def next_workout_id(workouts):
    """Gib die höchste vorhandene Trainings-ID plus eins zurück."""
    # Die Listenlänge reicht bei gelöschten Einträgen nicht als neue ID.
    highest = 0
    for workout in workouts:
        if workout["id"] > highest:
            highest = workout["id"]
    return highest + 1


def show_exercise_choices(exercises):
    """Zeige die Übungen mit Auswahlnummern ab eins."""
    print("Exercises:")
    for i in range(len(exercises)):
        exercise = exercises[i]
        print(f"{i + 1}. {exercise['name']} "
              f"({exercise['muscle_group']})")


def log_workout(exercises, workouts):
    """Erfasse ein geprüftes Training und gib den neuen Eintrag zurück."""
    if len(exercises) == 0:
        print("No exercises available. "
              "Please add an exercise first (menu option 2).")
        return None

    date = validation.read_date("Date (YYYY-MM-DD, empty = today): ")
    show_exercise_choices(exercises)
    number = validation.read_int(
        f"Exercise number (1-{len(exercises)}): ",
        1,
        len(exercises),
    )
    # Die sichtbare Auswahl beginnt bei eins, Listenpositionen bei null.
    exercise = exercises[number - 1]
    sets = validation.read_int(
        f"Sets ({MIN_SETS}-{MAX_SETS}): ",
        MIN_SETS,
        MAX_SETS,
    )
    reps = validation.read_int(
        f"Repetitions ({MIN_REPS}-{MAX_REPS}): ",
        MIN_REPS,
        MAX_REPS,
    )
    weight = validation.read_weight("Weight in kg (0 = bodyweight): ")

    # Erst nach allen Eingabeprüfungen wird die Trainingsliste verändert.
    workout = {
        "id": next_workout_id(workouts),
        "exercise_id": exercise["id"],
        "date": date,
        "sets": sets,
        "reps": reps,
        "weight": weight,
    }
    workouts.append(workout)

    print("Workout entered:")
    print(f" Date:   {workout['date']}")
    print(f" Exercise:   {exercise['name']}"
          f" ({exercise['muscle_group']})")
    print(f" Sets:   {workout['sets']}")
    print(f" Repetitions:   {workout['reps']}")
    print(f" Weight:   {workout['weight']} kg")
    # Der Eintrag liegt im Arbeitsspeicher; main.py veranlasst das Speichern.
    return workout


def find_exercise(exercises, exercise_id):
    """Gib die Übung mit der gesuchten ID zurück, sonst None."""
    for exercise in exercises:
        if exercise["id"] == exercise_id:
            return exercise
    return None


def format_workout(workout, exercises):
    """Erstelle eine lesbare Trainingszeile mit dem zugehörigen Übungsnamen."""
    exercise = find_exercise(exercises, workout["exercise_id"])
    if exercise is None:
        name = workout["exercise_id"]
    else:
        name = exercise["name"]
    return (f"{workout['date']} | {name} | "
            f"{workout['sets']} sets x {workout['reps']} reps | "
            f"{workout['weight']} kg")


def delete_workout(exercises, workouts):
    """Lösche nach Bestätigung einen Eintrag; gib bei Abbruch None zurück."""
    if len(workouts) == 0:
        print("No workouts to delete.")
        return None

    print("Workouts:")
    for i in range(len(workouts)):
        print(f" {i + 1}. {format_workout(workouts[i], exercises)}")

    number = validation.read_int(
        f"Number of the workout to delete "
        f"(1-{len(workouts)}, 0 = cancel): ",
        0,
        len(workouts),
    )
    if number == 0:
        print("Cancelled. Nothing was deleted.")
        return None

    selected = workouts[number - 1]
    confirmed = validation.read_yes_no(
        f"Delete '{format_workout(selected, exercises)}'? (y/n): "
    )
    if not confirmed:
        print("Cancelled. Nothing was deleted.")
        return None

    deleted = workouts.pop(number - 1)
    print("Workout deleted.")
    return deleted
