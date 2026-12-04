"""Wochenziel, verschiedene Trainingstage und erreichte Wochenserien."""

import datetime

from validation import read_int, read_yes_no


def week_start(day):
    """Gib den Montag der Woche des übergebenen Datums zurück."""

    # weekday zählt Montag als null und Sonntag als sechs.
    return day - datetime.timedelta(days=day.weekday())


def count_training_days(workouts, monday):
    """Zähle verschiedene Trainingstage von Montag bis Sonntag."""
    sunday = monday + datetime.timedelta(days=6)

    # Ein Datum zählt auch bei mehreren Trainingseinträgen nur einmal.
    days = set()
    for workout in workouts:
        day = datetime.date.fromisoformat(workout["date"])
        if monday <= day <= sunday:
            days.add(day)
    return len(days)


def count_streak(workouts, goal):
    """Zähle erreichte Wochen in Folge, beginnend mit der Vorwoche."""

    # Die laufende Woche zählt noch nicht zur Serie.
    monday = week_start(datetime.date.today()) - datetime.timedelta(days=7)
    streak = 0
    while count_training_days(workouts, monday) >= goal:
        streak += 1
        monday -= datetime.timedelta(days=7)
    return streak


def weekly_goal_menu(workouts, goal):
    """Zeige die Wochenauswertung und gib das bestätigte Ziel zurück."""
    days = count_training_days(workouts, week_start(datetime.date.today()))
    print(f"Training days this week: {days} of {goal}")
    print(f"Streak: {count_streak(workouts, goal)} week(s) in a row")

    if read_yes_no("Change weekly goal? (y/n): "):
        new_goal = read_int("New weekly goal (1-7): ", 1, 7)
        if read_yes_no(f"Change weekly goal to {new_goal}? (y/n): "):
            return new_goal
    return goal

