"""Historie, Gewichtsfortschritt und Volumen der Trainingsdaten."""

from exercises import sort_key


def workout_date(workout):
    """Gib das Datum im Format YYYY-MM-DD als Sortierwert zurück."""
    return workout["date"]


def get_history(workouts, exercise_id=None):
    """Gib passende Trainings als neue, nach Datum sortierte Liste zurück."""
    history = []
    for workout in workouts:
        if exercise_id is None or workout["exercise_id"] == exercise_id:
            history.append(workout)

    # Bei gleichem Datum bleibt die Erfassungsreihenfolge erhalten.
    return sorted(history, key=workout_date)


def select_exercise(exercises, allow_all=False):
    """Lies eine Übungs-ID; None steht für alle oder für einen Abbruch."""
    if not exercises:
        print("No exercises available.")
        return None

    if allow_all:
        print("0: (all)")
    else:
        print("0: Cancel")

    ordered_exercises = sorted(exercises, key=sort_key)
    for number, exercise in enumerate(ordered_exercises, start=1):
        print(f"{number}: {exercise['name']} ({exercise['muscle_group']})")

    while True:
        text = input("Choose an exercise: ").strip()
        try:
            number = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if number == 0:
            return None
        if 1 <= number <= len(ordered_exercises):
            return ordered_exercises[number - 1]["id"]

        print(f"Please choose a number from 0 to {len(ordered_exercises)}.")


def show_history(exercises, workouts):
    """Zeige die Trainingshistorie mit einem optionalen Übungsfilter."""
    if not workouts:
        print("No workouts available.")
        return

    exercise_id = select_exercise(exercises, allow_all=True)
    history = get_history(workouts, exercise_id)
    if not history:
        print("No workouts for this exercise.")
        return

    # Über die Übungs-ID lassen sich Namen für die Trainings nachschlagen.
    exercise_names = {}
    for exercise in exercises:
        exercise_names[exercise["id"]] = exercise["name"]

    print("Date | Exercise | Sets | Reps | Weight")
    for workout in history:
        exercise_name = exercise_names[workout["exercise_id"]]
        print(
            f"{workout['date']} | {exercise_name} | {workout['sets']} | "
            f"{workout['reps']} | {workout['weight']:g} kg"
        )


def get_progress(workouts, exercise_id):
    """Ermittle erstes, letztes und bestes Gewicht sowie die Veränderung."""
    history = get_history(workouts, exercise_id)
    if len(history) < 2:
        return None

    first_weight = history[0]["weight"]
    last_weight = history[-1]["weight"]
    best_weight = first_weight

    for workout in history:
        if workout["weight"] > best_weight:
            best_weight = workout["weight"]

    return {
        "first_weight": first_weight,
        "last_weight": last_weight,
        "best_weight": best_weight,
        "progress": last_weight - first_weight,
    }


def show_progress(exercises, workouts):
    """Zeige die Gewichte und ihre Veränderung für eine gewählte Übung."""
    exercise_id = select_exercise(exercises)
    if exercise_id is None:
        return

    progress = get_progress(workouts, exercise_id)
    if progress is None:
        print("Not enough entries (at least 2 needed).")
        return

    print(f"First weight: {progress['first_weight']:g} kg")
    print(f"Last weight: {progress['last_weight']:g} kg")
    print(f"Best weight: {progress['best_weight']:g} kg")
    print(f"Progress: {progress['progress']:+g} kg")


def volume_total(group_volume):
    """Gib die Volumensumme einer Muskelgruppe als Sortierwert zurück."""
    return group_volume["volume"]


def get_volume_by_muscle_group(exercises, workouts):
    """Summiere Sätze mal Wiederholungen mal Gewicht je Muskelgruppe."""
    # Die Übungs-ID verbindet jedes Training mit seiner Muskelgruppe.
    exercise_groups = {}
    for exercise in exercises:
        exercise_groups[exercise["id"]] = exercise["muscle_group"]

    group_volumes = {}
    for workout in workouts:
        muscle_group = exercise_groups[workout["exercise_id"]]
        volume = workout["sets"] * workout["reps"] * workout["weight"]

        if muscle_group not in group_volumes:
            group_volumes[muscle_group] = 0
        group_volumes[muscle_group] += volume

    result = []
    for muscle_group in group_volumes:
        result.append({
            "muscle_group": muscle_group,
            "volume": group_volumes[muscle_group],
        })

    return sorted(result, key=volume_total, reverse=True)


def show_volume(exercises, workouts):
    """Zeige das Gesamtvolumen der Muskelgruppen absteigend sortiert."""
    if not workouts:
        print("No workouts available.")
        return

    volumes = get_volume_by_muscle_group(exercises, workouts)
    print("Muscle group | Volume (sets x reps x kg)")
    for group in volumes:
        print(f"{group['muscle_group']}: {group['volume']:g}")


