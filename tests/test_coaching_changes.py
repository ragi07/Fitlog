"""Prüft Datenvalidierung, gemeinsame Speicherung und die Menüpausen."""

from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from main import main
from storage import load_data, save_data
from tests.sample_data import create_test_data


def invalid_examples():
    """Erstelle Daten mit fehlenden Feldern oder ungültigen Übungsreferenzen."""
    examples = []
    for key in ["format", "exercises", "workouts", "weekly_goal"]:
        data = create_test_data()
        del data[key]
        examples.append(data)
    for key in ["id", "name", "muscle_group"]:
        data = create_test_data()
        del data["exercises"][0][key]
        examples.append(data)
    for key in ["id", "exercise_id", "date", "sets", "reps", "weight"]:
        data = create_test_data()
        del data["workouts"][0][key]
        examples.append(data)
    data = create_test_data()
    data["workouts"][0]["exercise_id"] = 999
    examples.append(data)
    data = create_test_data()
    data["exercises"][1]["id"] = data["exercises"][0]["id"]
    examples.append(data)
    return examples


class CoachingChangesTests(unittest.TestCase):
    def setUp(self):
        self.previous_folder = Path.cwd()
        self.temporary_folder = tempfile.TemporaryDirectory()
        os.chdir(self.temporary_folder.name)
        self.data = create_test_data()
        self.assertTrue(save_data(self.data))
        self.file = Path("data/fitlog.json")
        self.before_file = self.file.read_bytes()

    def tearDown(self):
        os.chdir(self.previous_folder)
        self.temporary_folder.cleanup()

    def test_invalid_keys_and_references_are_not_saved(self):
        for number, data in enumerate(invalid_examples()):
            with self.subTest(example=number):
                previous_data = deepcopy(self.data)
                with redirect_stdout(StringIO()):
                    self.assertFalse(save_data(data, previous_data))
                self.assertEqual(data, self.data)
                self.assertEqual(self.file.read_bytes(), self.before_file)

    def test_invalid_loaded_data_stops_without_overwriting(self):
        for number, data in enumerate(invalid_examples()):
            with self.subTest(example=number):
                text = json.dumps(data)
                self.file.write_text(text, encoding="utf-8")
                with redirect_stdout(StringIO()):
                    with self.assertRaises(SystemExit):
                        load_data()
                self.assertEqual(self.file.read_text(encoding="utf-8"), text)

    def test_write_errors_restore_memory_and_keep_file(self):
        for operation in ["os.makedirs", "json.dump", "os.replace"]:
            with self.subTest(operation=operation):
                data = deepcopy(self.data)
                data["weekly_goal"] = 5
                with patch("storage." + operation, side_effect=OSError):
                    with redirect_stdout(StringIO()):
                        self.assertFalse(save_data(data, deepcopy(self.data)))
                self.assertEqual(data, self.data)
                self.assertEqual(self.file.read_bytes(), self.before_file)

    def test_partial_write_keeps_previous_file(self):
        def fail_during_write(data, stream, **kwargs):
            stream.write('{"format":')
            raise OSError("disk full")

        data = deepcopy(self.data)
        data["weekly_goal"] = 5
        with patch("storage.json.dump", side_effect=fail_during_write):
            with redirect_stdout(StringIO()):
                self.assertFalse(save_data(data, deepcopy(self.data)))
        self.assertEqual(data, self.data)
        self.assertEqual(self.file.read_bytes(), self.before_file)

    def test_unchanged_data_is_not_written(self):
        with patch("storage.os.replace") as replace:
            self.assertTrue(save_data(self.data, deepcopy(self.data)))
        replace.assert_not_called()

    def test_first_start_write_error_does_not_open_menu(self):
        self.file.unlink()
        with patch("storage.os.replace", side_effect=OSError):
            with patch("builtins.input") as question:
                with redirect_stdout(StringIO()):
                    main()
        question.assert_not_called()
        self.assertFalse(self.file.exists())

    def test_next_action_uses_restored_lists_after_write_error(self):
        original_replace = os.replace
        attempts = 0

        def fail_once(source, target):
            nonlocal attempts
            attempts += 1
            if attempts == 1:
                raise OSError("write error")
            return original_replace(source, target)

        answers = ["2", "Cancelled exercise", "1", "",
                   "2", "Saved exercise", "2", "", "0"]
        with patch("storage.os.replace", side_effect=fail_once):
            with patch("builtins.input", side_effect=answers):
                with redirect_stdout(StringIO()):
                    main(self.data)
        self.assertEqual(attempts, 2)
        self.assertEqual(load_data(), self.data)
        self.assertEqual(len(self.data["exercises"]), 3)
        self.assertEqual(self.data["exercises"][-1]["name"], "Saved exercise")

    def test_each_action_waits_for_enter_and_exit_does_not(self):
        answers = ["8", "", "9", "n", "", "0"]
        with patch("builtins.input", side_effect=answers) as question:
            with redirect_stdout(StringIO()):
                main(self.data)
        prompts = [call.args[0] for call in question.call_args_list]
        self.assertEqual(len(prompts), 6)
        self.assertIn("Press Enter", prompts[1])
        self.assertIn("Press Enter", prompts[4])
        self.assertIn("Choose an option", prompts[-1])


if __name__ == "__main__":
    unittest.main()
