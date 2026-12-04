"""Eingabeprüfungen mit erneuter Abfrage bei ungültigen Werten."""

import datetime
import math

MENU_MIN = 0
MENU_MAX = 10


def read_int(prompt, min_value, max_value):
    """Lies eine ganze Zahl im erlaubten Bereich; frage bei Fehlern erneut."""
    while True:
        text = input(prompt)
        try:
            number = int(text)
        except ValueError:
            print(f"Invalid input! Please enter a whole number "
                  f"from {min_value} to {max_value}.")
            continue

        if number < min_value or number > max_value:
            print(f"Invalid input! Please enter a whole number "
                  f"from {min_value} to {max_value}.")
            continue

        return number


def read_menu_choice():
    """Lies eine gültige Menünummer von null bis zehn."""
    return read_int(
        f"Choose an option ({MENU_MIN}-{MENU_MAX}): ",
        MENU_MIN,
        MENU_MAX,
    )


def read_weight(prompt):
    """Lies ein endliches Gewicht ab null; akzeptiere Punkt und Komma."""
    while True:
        text = input(prompt).strip().replace(",", ".")
        try:
            weight = float(text)
        except ValueError:
            print("Invalid weight! Please enter a number of at least 0.")
            continue

        # float akzeptiert auch inf und nan; Gewichte müssen endlich sein.
        if not math.isfinite(weight):
            print("Invalid weight! Please enter a normal number, "
                  "not 'inf' or 'nan'.")
            continue

        if weight < 0:
            print("Invalid weight! The weight must be at least 0 kg.")
            continue

        return weight


def is_valid_date(text):
    """Prüfe Format YYYY-MM-DD und Gültigkeit des Kalenderdatums."""
    if len(text) != 10 or text[4] != "-" or text[7] != "-":
        return False
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def read_date(prompt):
    """Lies ein gültiges Datum; eine leere Eingabe bedeutet heute."""
    while True:
        text = input(prompt).strip()
        if text == "":
            return datetime.date.today().isoformat()
        if is_valid_date(text):
            return text
        print("Invalid date! Please use the format YYYY-MM-DD " \
        "with a real calendar day.")


def read_yes_no(prompt):
    """Frage bis zu y oder n erneut; gib True für y und False für n zurück."""
    while True:
        answer = input(prompt).strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Invalid answer! Please enter y (yes) or n (no).")
