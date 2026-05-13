import unittest
from unittest.mock import patch
from console_ui import ConsoleMenu, InputField, NonEmptyValidator


class TestConsoleMenu(unittest.TestCase):

    @patch('builtins.input', side_effect=['1'])
    def test_valid_menu_choice(self, mock_input):
        menu = ConsoleMenu(
            "Main Menu",
            ["Start", "Exit"]
        )

        result = menu.get_choice()

        self.assertEqual(result, "Start")

    @patch('builtins.input', side_effect=['5', '2'])
    def test_invalid_then_valid_choice(self, mock_input):
        menu = ConsoleMenu(
            "Main Menu",
            ["Start", "Exit"]
        )

        result = menu.get_choice()

        self.assertEqual(result, "Exit")


class TestInputField(unittest.TestCase):

    @patch('builtins.input', side_effect=['Hello'])
    def test_valid_input(self, mock_input):
        field = InputField(
            "Enter text:",
            NonEmptyValidator()
        )

        result = field.get_input()

        self.assertEqual(result, "Hello")

    @patch('builtins.input', side_effect=['', 'World'])
    def test_empty_then_valid_input(self, mock_input):
        field = InputField(
            "Enter text:",
            NonEmptyValidator()
        )

        result = field.get_input()

        self.assertEqual(result, "World")


if __name__ == '__main__':
    unittest.main()