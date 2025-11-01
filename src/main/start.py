import sys
from typing import Callable
from src.processing.process import process
from src.types.types import Context


class Chatbot:
    def __init__(
        self,
        input_: Callable[[str], str] = input,
        print_: Callable[[str], None] = print,
        is_debug: bool = False,
    ):
        self.input = input_
        self.print = print_

        # loading in this pre-trained model can take a while, so add indicator
        if print == print_ and is_debug:
            print("\033[2mLoading...\033[0m", end="", flush=True)

        # do slow things here...
        self.context: Context = {"name": None, "is_debug": is_debug}

        if print == print_ and is_debug:
            # wipe the line
            sys.stdout.write("\r\033[K")

    def start(self):
        self.print("\033[34m\033[1mBot:\033[0m \033[34mHello! What's your name?\033[0m")
        while True:
            (response, should_end) = process(
                self.input("\033[1mYou: \033[0m"), self.context
            )
            if should_end:
                break
            else:
                self.print(f"\033[34m\033[1mBot:\033[0m \033[34m{response}\033[0m")

    def run(self, input: str):
        return process(input, self.context)[0]


if __name__ == "__main__":
    bot = Chatbot(is_debug=len(sys.argv) > 1)
    bot.start()
