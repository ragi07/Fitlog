"""Hauptmenü und gemeinsamer Programmablauf von FitLog."""
from copy import deepcopy

from exercises import show_exercises, add_exercise, search_exercises
from analytics import show_history, show_progress, show_volume
from goals import weekly_goal_menu
from report import export_weekly_report
from storage import load_data, save_data
from validation import read_menu_choice
from workouts import log_workout, delete_workout

MENU_OPTIONS = {
    "1": "Show exercises",
    "2": "Add exercise",
    "3": "Search exercises",
    "4": "Add workout",
    "5": "Delete workout",
    "6": "Show history",
    "7": "Show progress",
    "8": "Show volume per muscle group",
    "9": "Weekly goal",
    "10": "Export weekly report (CSV)",
    "0": "Exit",
}


def show_menu():
    """Zeige die verfügbaren Menüpunkte mit ihren Auswahlnummern."""
    print("\nFitLog")
    for number, label in MENU_OPTIONS.items():
        print(f"{number}: {label}")


def main(data=None):
    """Lade die Daten und führe Menüaktionen bis zum Beenden aus."""
    if data is None:
        data = load_data()
    if data is None:
        return

    while True:
        show_menu()
        choice = str(read_menu_choice())

        if choice == "0":
            print("Goodbye!")
            return

        previous_data = None
        if choice in ["2", "4", "5", "9"]:

            # Eine tiefe Kopie sichert auch die enthaltenen Listen.
            previous_data = deepcopy(data)

        # Nach einer Rücknahme die aktuellen Listen erneut zuweisen.
        exercises = data["exercises"]
        workouts = data["workouts"]

        if choice == "1":
            show_exercises(exercises)
        elif choice == "2":
            add_exercise(exercises)
        elif choice == "3":
            search_exercises(exercises)
        elif choice == "4":
            log_workout(exercises, workouts)
        elif choice == "5":
            delete_workout(exercises, workouts)
        elif choice == "6":
            show_history(exercises, workouts)
        elif choice == "7":
            show_progress(exercises, workouts)
        elif choice == "8":
            show_volume(exercises, workouts)
        elif choice == "9":
            data["weekly_goal"] = weekly_goal_menu(
                workouts, data["weekly_goal"]
            )
        elif choice == "10":
            export_weekly_report(exercises, workouts, data["weekly_goal"])

        if previous_data is not None:
            save_data(data, previous_data)

        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()


