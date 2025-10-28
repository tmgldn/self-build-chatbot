from typing import Tuple, Union

from src.processing.alias import thesaurus_based_choice
from src.types.types import Context

from nltk.stem.wordnet import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import nltk

import os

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


lemmatiser = WordNetLemmatizer()

# assumption for checkpoint only: these stopwords are adequate
# but this stopwords list can definitely be improved
stops: set[str] = set()
with open(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "stopwords.txt"),
    "r",
    encoding="utf-8",
) as f:
    for line in f:
        line = line.strip()
        if len(line) > 0 and not line.startswith("#"):
            stops.add(line)


def safe_pos(pos: str) -> Union[str, None]:
    if pos == "VERB":
        return "v"
    if pos == "NOUN":
        return "n"
    if pos == "ADJ":
        return "a"
    if pos == "ADV":
        return "r"
    return None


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
        pos_tagged: list[tuple[str, str]] = nltk.pos_tag(
            word_tokenize(user_input), tagset="universal"
        )
        # assumption for checkpoint only: each message is a single sentence
        # but by project end, I will be splitting these into statements

        lemmatised: list[tuple[str, str, str]] = []
        for word, pos_ in pos_tagged:
            if word == "'s" and pos_ == "VERB":
                # 'It is' contraction - strip "'s" in this case only
                # since 'is' is already marked as a stopword...
                # but if POS is PRT then it can stay
                continue

            pos = safe_pos(pos_)

            alias = thesaurus_based_choice(word, pos)
            # ^ this function is very slow at the moment
            # but its probably quite easy to cache tbh

            if pos is not None:
                w = lemmatiser.lemmatize(alias, pos=pos).lower()
                if w not in stops:
                    lemmatised.append((w, pos_, word))
            elif pos_ != ".":
                w = word.lower()
                if w not in stops:
                    lemmatised.append((w, pos_, word))

        # print(lemmatised)

        return (" ".join(map(lambda x: x[0], lemmatised)), False)

        # print(post)


# lower = user_input.lower()
# if lower == "quit" or lower == "exit":
#     return ("Goodbye!", True)
# else:
#     return (
#         f"{context['name']} said a message with length {len(user_input)}",
#         False,
#     )
