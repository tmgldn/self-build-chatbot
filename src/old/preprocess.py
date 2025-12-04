import re
from typing import Union

from nltk.stem.wordnet import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import nltk
import json
import os
from joblib import load
from nltk.stem.snowball import SnowballStemmer
import unicodedata

stemmer = SnowballStemmer("english")


def unicode_to_ascii(text: str) -> str:
    return (
        unicodedata.normalize(
            "NFKD",  # accents
            re.sub(
                r"[‘’]",  # single quotes
                "'",
                re.sub(
                    r"[“”]",  # double quotes
                    '"',
                    re.sub(
                        r"[–—]",  # dashes
                        " - ",
                        re.sub(r"[…]", "...", text),  # ellipses
                    ),
                ),
            ),
        )
        .encode("ascii", "ignore")
        .decode("ascii")
    )


# forces it to load in at start
lemmatiser = WordNetLemmatizer()
lemmatiser.lemmatize("test", pos="n")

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

swaps: dict[str, str] = {}
with open(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "swaps.json"),
    "r",
    encoding="utf-8",
) as f:
    swaps = json.load(f)


thesaurus: dict[str, dict[str, str]] = load("data/thesaurus.joblib")  # type: ignore


def thesaurus_based_choice(word: str, pos: Union[str, None] = None):
    if pos is not None and word in thesaurus:
        return thesaurus[word][pos]

    return word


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


def to_tokens(text: str) -> list[tuple[str, str, str]]:
    raw_tokens: list[str] = word_tokenize(unicode_to_ascii(text))
    for i in range(len(raw_tokens)):
        l_token = raw_tokens[i].lower()
        if l_token in swaps:
            raw_tokens[i] = swaps[l_token]

    pos_tagged: list[tuple[str, str]] = nltk.pos_tag(raw_tokens, tagset="universal")

    # assumption for checkpoint only: each message is a single sentence
    # but by project end, I may split these into statements
    tokens: list[tuple[str, str, str]] = []
    for word, pos_ in pos_tagged:
        # temporary
        if pos_ == ".":
            continue

        pos = safe_pos(pos_)
        w = (
            word
            if pos is None
            else thesaurus_based_choice(
                lemmatiser.lemmatize(word, pos=pos).lower(), pos
            )
        ).lower()
        if w not in stops:
            tokens.append((stemmer.stem(w), pos_, word))

    return tokens
