import random
from typing import Dict, Any, Tuple, Callable, List, Optional

# Type aliases for clarity
NodeId = str
Context = Dict[str, Any]
NodeFunction = Callable[[List[str], Context], str]
ClassifierFunction = Callable[[List[str], Context], Tuple[float, NodeId]]
Node = Tuple[NodeId, NodeFunction, List[ClassifierFunction]]


def c(pattern: str, next_node: NodeId) -> ClassifierFunction:
    """Create a classifier that matches a pattern and returns a fixed score and next node."""

    def classifier(tokens: List[str], ctx: Context) -> Tuple[float, NodeId]:
        if pattern in " ".join(tokens).lower():
            return (1.0, next_node)
        return (0.0, next_node)

    return classifier


def f(
    score_func: Callable[[List[str], Context, NodeId], float], next_node: NodeId
) -> ClassifierFunction:
    """Create a classifier that uses a custom score function."""

    def classifier(tokens: List[str], ctx: Context) -> Tuple[float, NodeId]:
        score = score_func(tokens, ctx, next_node)
        return (score, next_node)

    return classifier


def process_input(
    user_input: str, current_node: Node, ctx: Context
) -> Tuple[str, NodeId]:
    """Process user input and determine the next node and bot message."""
    tokens = user_input.lower().split()
    _, node_func, classifiers = current_node

    # Get the bot's message for this node
    bot_msg = node_func(tokens, ctx)

    # Evaluate all classifiers
    scores = [classifier(tokens, ctx) for classifier in classifiers]

    # Choose the classifier with the highest score
    best_score, next_node = max(scores, key=lambda x: x[0])

    # If no classifier matches, stay in the current node
    if best_score <= 0.0:
        return bot_msg, current_node[0]

    return bot_msg, next_node


# Example node
def what_is_name_node_func(tokens: List[str], ctx: Context) -> str:
    """Example node function for asking the user's name."""
    if ctx.get("has_already_been_asked_name", False):
        return "A"
    else:
        ctx["has_already_been_asked_name"] = True
        return "B"


what_is_name_node: Node = (
    "hello_what_is_name",
    what_is_name_node_func,
    [
        c("my name is", "how_can_i_help_node"),
        f(lambda tokens, ctx, node: 1.0, "what_is_name_node"),
    ],
)

# Example nodes (placeholders)
start_node: Node = what_is_name_node
end_node: NodeId = "end"
how_can_i_help_node: Node = (
    "how_can_i_help",
    lambda tokens, ctx: "How can I help you?",
    [c("goodbye", end_node), f(lambda tokens, ctx, node: 0.5, "what_is_name_node")],
)


def run():
    """Run the chatbot state machine."""
    bot_msg = "Hello"
    current_node = start_node
    ctx = {}

    while current_node[0] != end_node:
        print(bot_msg)
        user_input = input("> ")
        bot_msg, next_node_id = process_input(user_input, current_node, ctx)

        # Find the next node by ID (in a real app, use a node registry)
        if next_node_id == "what_is_name_node":
            current_node = what_is_name_node
        elif next_node_id == "how_can_i_help_node":
            current_node = how_can_i_help_node
        else:
            print("Unknown node, ending conversation.")
            break


if __name__ == "__main__":
    run()
