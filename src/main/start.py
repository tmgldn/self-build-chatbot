from typing import Any, Callable, Dict

from src.processing.process import process


class Chatbot:
    def __init__(
        self,
        input: Callable[[str], str] = input,
        print: Callable[[str], None] = print,
    ):
        self.input = input
        self.print = print
        self.context: Dict[str, Any] = {}

    def run(self):
        # todo: 'quit' to exit.
        self.print("Hey! What's your name?")
        while True:
            (response, should_end) = process(self.input("You: "), self.context)

            self.print(f"Bot: {response}")
            if should_end:
                break


if __name__ == "__main__":
    bot = Chatbot()
    bot.run()
