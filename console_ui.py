class Validator:

    def validate(self, text):
        return True


class NonEmptyValidator(Validator):

    def validate(self, text):
        return len(text.strip()) > 0


class InputField:

    def __init__(self, prompt, validator=None):
        self.prompt = prompt
        self.validator = validator

    def get_input(self):

        while True:
            text = input(self.prompt + " ")

            if self.validator is None:
                return text

            if self.validator.validate(text):
                return text

            print("Invalid input")


class ConsoleMenu:

    def __init__(self, title, items):
        self.title = title
        self.items = items

    def display(self):

        print(self.title)

        for index, item in enumerate(self.items, start=1):
            print(f"{index}. {item}")

    def get_choice(self):

        while True:

            self.display()

            choice = input("Select item: ")

            if not choice.isdigit():
                print("Invalid choice")
                continue

            choice = int(choice)

            if 1 <= choice <= len(self.items):
                return self.items[choice - 1]

            print("Invalid choice")