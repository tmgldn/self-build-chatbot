from typing import Tuple

from src.processing.preprocess import to_tokens
from src.processing.intents import (
    discoverability,
    identity,
    is_cli_command,
    question_answering,
    small_talk,
)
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
                f"Nice to meet you, {name}! What can I do for you?"
                + (
                    "\n\033[0m\033[2m(to end the chat type 'quit' or 'exit')\033[0m"
                    if context["is_debug"]
                    else ""
                ),
                False,
            )
    else:
        tokens = to_tokens(user_input)

        if len(tokens) == 1 and (tokens[0][0] == "exit" or tokens[0][0] == "quit"):
            return ("", True)

        if context["is_debug"]:
            print("\033[2m" + " ".join(map(lambda x: x[0], tokens)) + "\033[0m")

        max_p = -0.1
        max_m = ""

        for p_fn in [
            is_cli_command,
            identity,
            small_talk,
            discoverability,
            question_answering,
        ]:
            (p, m) = p_fn(tokens, context)
            if p > max_p:
                max_p = p
                max_m = m
                if max_p == 1:
                    break

        return (max_m, False)
