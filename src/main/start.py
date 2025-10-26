import sys
from typing import Callable
import spacy
from src.processing.process import process
from src.types.types import Context


class Chatbot:
    def __init__(
        self,
        input_: Callable[[str], str] = input,
        print_: Callable[[str], None] = print,
    ):
        self.input = input_
        self.print = print_

        # loading in this pre-trained model can take a while, so add indicator
        if print == print_:
            print("\033[2mLoading...\033[0m", end="", flush=True)

        self.context: Context = {"nlp": spacy.load("en_core_web_lg"), "name": None}

        if print == print_:
            # wipe the line
            sys.stdout.write("\r\033[K")

    def start(self):
        self.print("\033[34m\033[1mBot:\033[0m \033[34mHello! What's your name?\033[0m")
        while True:
            (response, should_end) = process(
                self.input("\033[1mYou: \033[0m"), self.context
            )
            self.print(f"\033[34m\033[1mBot:\033[0m \033[34m{response}\033[0m")
            if should_end:
                break

    def run(self, input: str):
        return process(input, self.context)[0]


if __name__ == "__main__":
    bot = Chatbot()
    bot.start()
