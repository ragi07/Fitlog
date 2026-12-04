"""Manueller Test der Menü-, Gewichts-, Datums- und Ja/Nein-Eingaben.

Jeweils zuerst ungültige Werte und danach eine gültige Eingabe ausprobieren."""

import validation
print("Test 1: Menü (erlaubt 0-10)")
print("Ergebnis:", validation.read_menu_choice())
print("Test 2: Gewicht (erlaubt Zahl ab 0)")
print("Ergebnis:", validation.read_weight("Weight in kg: "))
print("Test 3: Datum (YYYY-MM-DD, leer = heute)")
print("Ergebnis:", validation.read_date("Date: "))
print("Test 4: Ja/Nein (y oder n)")
print("Ergebnis:", validation.read_yes_no("Continue? (y/n): "))
