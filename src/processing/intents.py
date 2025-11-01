import subprocess
from src.processing.preprocess import to_tokens
from src.types.types import Context
from joblib import load
from sklearn.metrics.pairwise import cosine_similarity


def stdout(cmd_args: list[tuple[str, str, str]]) -> str:
    return (
        subprocess.run(
            list(map(lambda x: x[2], cmd_args)),
            capture_output=True,
        )
        .stdout.decode("utf-8")
        .strip()
    )


def is_cli_command(tokens: list[tuple[str, str, str]], _: Context) -> tuple[float, str]:
    if len(tokens) > 0:
        if tokens[0][2] == "ls" or tokens[0][2] == "pwd" or tokens[0][2] == "whoami":
            return (1.0, "\n" + stdout(tokens))
    return (0.0, "... unable to run your cli command ...")


POSITIVE_X: set[str] = set(
    [
        "good",
        "well",
        "happi",
        "antic",  # fantastic
        "great",
        "excel",
    ]
)

NEGATIVE_X: set[str] = set(
    [
        "bad",
        "sad",
        "unhappi",
        "unwel",
        "atroci",  # awful, dreadful
    ]
)

WEATHER_X: set[str] = set(
    [
        "weather",
        "rain",
        "cheeri",  # sunny
        "wind",
        "blowi",  # windy
        "snow",
        "snowi",
    ]
)


def small_talk(tokens: list[tuple[str, str, str]], _: Context) -> tuple[float, str]:
    token_set = set(map(lambda token: token[0], tokens))

    if not token_set.isdisjoint(WEATHER_X):
        return (1.0, "The weather inside this computer is hot and dusty")

    for i in range(len(tokens)):
        if i >= 2:
            t_1 = tokens[i - 2][0]
            t_2 = tokens[i - 1][0]
            t_3 = tokens[i][0]
            if t_1 == "i" and t_2 == "not":
                if t_3 in POSITIVE_X:
                    return (1.0, "Sorry to hear that 🙁")
                if t_3 in NEGATIVE_X:
                    return (1.0, "Cool 😎")

        if i >= 1:
            t_1 = tokens[i - 1][0]
            t_2 = tokens[i][0]
            if t_1 == "what" and t_2 == "up":  # what(s) up
                return (1.0, "Nothing much")
            if t_1 == "thank" and t_2 == "you":
                return (1.0, "No problem!")
            if t_1 == "i" and t_2 in POSITIVE_X:
                return (1.0, "Glad to hear it 😄")
            if t_1 == "i" and t_2 in NEGATIVE_X:
                return (1.0, "Sorry to hear it 😔")
            if (
                t_1 == "how"
                and (t_2 == "you" or t_2 == "travel" or t_2 == "day" or t_2 == "life")
            ) or (
                t_1 == "you" and (t_2 in POSITIVE_X or t_2 in NEGATIVE_X)
            ):  # how(s) {it going|you}
                return (1.0, "Not bad, very busy 😌")

        if tokens[i][0] == "hello":
            return (1.0, "Hey!")

        if tokens[i][2].lower() == "thanks":
            return (1.0, "No problem!")

    return (0.1, "I have no idea what you're on about")


DISCOVERABILITY_DEFINITE: set[str] = set(
    [
        "aid",  # help
        "function",
        "capabl",
        "chatbot",
        "army_intellig",  # AI
    ]
)

DISCOVERABILITY_LIKELY: set[str] = set(
    [
        "you",
        "power",
        "abil",
        "tool",
        "world_pow",  # superpower
    ]
)

DISCOVERABILITY_ALL = DISCOVERABILITY_LIKELY.union(DISCOVERABILITY_DEFINITE)


canned_helresponse = "\n" + (
    """
My main purpose is to help you [...as yet unsure].

But I can also:
- engage in small talk
- keep track of who you are over a conversation
- answer some general knowledge questions
""".strip()
)


def discoverability(
    tokens: list[tuple[str, str, str]], _: Context
) -> tuple[float, str]:
    token_set = set(map(lambda token: token[0], tokens))

    if len(tokens) >= 1 and tokens[0][0] in DISCOVERABILITY_ALL:
        return (0.7 if tokens[0][0] == "you" else 1.0, canned_helresponse)
    if len(tokens) >= 2:
        if tokens[0][0] == "who" and tokens[1][0] == "you":
            return (
                1.0,
                "I am a chatbot. With an as-yet undefined personality."
                + "\n"
                + canned_helresponse,
            )
        if tokens[0][0] == "what" and (
            tokens[1][0] == "you" or tokens[1][0] in DISCOVERABILITY_DEFINITE
        ):
            return (1.0, canned_helresponse)

    if token_set.isdisjoint(DISCOVERABILITY_ALL):
        return (0.0, canned_helresponse)
    else:
        return (
            0.6 if token_set.isdisjoint(DISCOVERABILITY_DEFINITE) else 0.8,
            canned_helresponse,
        )


IDENTITY_LIKELY: set[str] = set(["i", "name", "who"])


def identity(tokens: list[tuple[str, str, str]], context: Context) -> tuple[float, str]:
    if len(tokens) >= 2:
        if tokens[0][0] == "what" and tokens[1][0] == "name":
            return (
                1.0,
                f"Your name is {context['name']}",
            )

    token_set = set(map(lambda token: token[0], tokens))
    size = len(IDENTITY_LIKELY.intersection(token_set))
    return (
        max(0.0, min(1.0, size * 0.34)),
        f"Your name is {context['name']}",
    )


def analyser(doc):
    return list(
        map(
            lambda x: x[0],
            filter(
                lambda x: x[1] != ".",
                to_tokens(doc),
            ),
        )
    )


m = load("data/questions_matrix.joblib")
answers = load("data/answers.joblib")
vector_features = load("data/questions_features.joblib")
vector_map = {}
for i, feature in enumerate(vector_features):
    vector_map[feature] = i

transformer = load("data/questions_transformer.joblib")


def question_answering(
    tokens: list[tuple[str, str, str]], _: Context
) -> tuple[float, str]:
    raw_counts = [0] * m.shape[1]
    for token in tokens:
        if token[0] in vector_map:
            raw_counts[vector_map[token[0]]] += 1

    similarities = cosine_similarity(transformer.transform([raw_counts]), m)
    q_index, q_p = sorted(
        enumerate(list(similarities[0])), key=lambda k: k[1], reverse=True
    )[0]

    return (q_p, answers[q_index])
