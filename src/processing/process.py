from typing import Tuple

from src.types.types import Context

name_prefixes = [
    " is ",
    " called ",
    "call me ",
    "i'm ",
    "i am ",
    " as ",
    " name to ",
    " it to",
]


def process(user_input: str, context: Context) -> Tuple[str, bool]:
    if context["name"] is None:
        lower = user_input.lower()

        name = user_input.strip()
        latest_index = 0

        for name_prefix in name_prefixes:
            if name_prefix in lower:
                index = lower.rfind(name_prefix)
                if index < 0:
                    continue
                index += len(name_prefix)
                if index > latest_index:
                    latest_index = index
                break

        name = user_input[latest_index:].strip()

        if len(name) == 0:
            return (
                "Sorry, I didn't get that! What's your name?",
                False,
            )
        else:
            context["name"] = name
            return (
                f"Nice to meet you, {name}!\n     What can I help you with?\n     \033[0m\033[2m(to end the chat type 'quit' or 'exit')\033[0m",
                False,
            )
    else:
        lower = user_input.lower()
        if lower == "quit" or lower == "exit":
            return ("Goodbye!", True)
        else:
            return (
                f"{context['name']} said a message with length {len(user_input)}",
                False,
            )
