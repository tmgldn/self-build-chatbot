from src.helpers.helpers import no_effect, say
from src.states.states import get_node
from src.types.types import (
    BotMessage,
    BotMessageFn,
    ClassMeta,
    ClassFnMeta,
    ClassMlMeta,
    Context,
    EffectFn,
    Intent,
    NodeId,
)


def input_to_tokens(user_input) -> list[str]:
    # TODO: implement this fully
    return user_input.lower().split()


def ml_classify(user_input, classes: list[ClassMlMeta]) -> list[tuple[float, Intent]]:
    # TODO: implement this
    return []


ClassResult = tuple[float, NodeId, BotMessageFn, EffectFn]


def process_input(
    user_input: str, classifiers: list[ClassMeta], ctx: Context
) -> tuple[BotMessage, NodeId]:
    tokens = input_to_tokens(user_input)
    ml_classes: list[ClassMlMeta] = list(filter(lambda x: x[0] == "ml", classifiers))  # type: ignore
    fn_classes: list[ClassFnMeta] = list(filter(lambda x: x[0] == "fn", classifiers))  # type: ignore

    results: list[ClassResult] = []

    if len(ml_classes) > 0:
        for confidence, intent in ml_classify(tokens, ml_classes):
            ml_class_idx = 0
            for idx, ml_class in enumerate(ml_classes):
                if ml_class[1] == intent:
                    ml_class_idx = idx
                    break
            _, intent, node_id, message_fn, effect_fn = ml_classes[ml_class_idx]
            results.append((confidence, node_id, message_fn, effect_fn))

    for _, fn in fn_classes:
        for confidence, node_id, message_fn, effect_fn in fn(tokens, ctx):
            results.append((confidence, node_id, message_fn, effect_fn))

    max_result = (
        0.1,
        ctx["node_id"],
        say("Sorry, I couldn't quite get that, try again."),
        no_effect,
    )
    for result in results:
        if result[0] >= max_result[0]:
            max_result = result

    _, node_id, message_fn, effect_fn = max_result

    effect_fn(tokens, ctx)

    return (
        message_fn(tokens, ctx),
        node_id,
    )


def run():
    print("Hello! What is your name?")
    node_id = "what_is_your_name"
    ctx: Context = {"node_id": node_id, "name": None}

    while node_id != "end":
        ctx["node_id"] = node_id
        _, classifiers = get_node(node_id)
        user_input = input("> ")
        bot_msg, node_id = process_input(user_input, classifiers, ctx)
        print(bot_msg)


if __name__ == "__main__":
    run()
