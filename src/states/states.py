from src.helpers.helpers import goto, no_effect, say
from src.types.types import ClassFnMeta, Context, Node, NodeId, Token


def mock_node_tuple(tokens: list[Token], ctx: Context):
    return []


MID_ACTION_NODE_IDS = set([""])


def quit_or_confirm(_t: list[Token], ctx: Context):
    return "confirm_quit" if ctx["node_id"] in MID_ACTION_NODE_IDS else "quit"


def quit_or_confirm_msg(_t: list[Token], ctx: Context):
    return (
        "You're in the middle of something - are you sure you'd like to quit?"
        if ctx["node_id"] in MID_ACTION_NODE_IDS
        else "Bye!"
    )


# ClassMlMeta = tuple[Literal["ml"], Intent, NodeId, BotMessageFn, EffectFn]
# # plain Python classifiers
# ClassFnMeta = tuple[
#     Literal["fn"],
#     Callable[
#         [list[Token], Context], list[Tuple[float, NodeId, BotMessageFn, EffectFn]]
#     ],
# ]

NOT_IMPLEMENTED: ClassFnMeta = ("fn", mock_node_tuple)

NODES: list[Node] = [
    (
        "what_is_your_name",
        [
            (
                "ml",
                "my_name_is",
                goto("general"),
                say("Hello <name>! How can I help you today?"),
                no_effect,  # TODO: should read name
            ),
            (
                "fn",
                lambda _t, _c: [
                    (
                        0.11,
                        "what_is_your_name",
                        say("Sorry - I didn't get that - what should I call you?"),
                        no_effect,
                    )
                ],
            ),
        ],
    ),
    # nodes not expecting specific answer
    (
        "general",
        [
            # edges that just come straight back to general
            (
                "ml",
                "what_can_you_do",
                goto("general"),
                say(
                    "I can help with creating calendar events. I can also <TODO: ...>. What can I help you with?"
                ),
                no_effect,  # TODO: should read name
            ),
            (
                "ml",
                "whats_my_name",
                goto("general"),
                say("I believe your name is <name>"),
                no_effect,
            ),
            (
                "ml",
                "hows_the_weather",
                goto("general"),
                say("I'm sorry but I don't have real-time weather data..."),
                no_effect,
            ),
            (
                "ml",
                "unactionable_message",
                goto("general"),
                say("I'm sorry but I couldn't make sense of that..."),
                no_effect,
            ),
            # edges that go to different nodes
            (
                "ml",
                "change_my_name",
                goto("what_would_you_like_to_change_your_name_to"),
                say("What would you like to change your name to?"),
                no_effect,
            ),
            (
                "ml",
                "quit_chatbot",
                quit_or_confirm,
                quit_or_confirm_msg,
                no_effect,
            ),
        ],
    ),
    #
    (
        "confirm_quit",
        [
            (
                "ml",
                "quit_chatbot",
                goto("quit"),
                say("Bye!"),
                no_effect,
            ),
            (
                "ml",
                "confirm",
                goto("quit"),
                say("Bye!"),
                no_effect,
            ),
        ],
    ),
    #
    (
        "what_would_you_like_to_change_your_name_to",
        [NOT_IMPLEMENTED],
    ),
    (
        "what_would_you_like_to_change_your_theme_to",
        [NOT_IMPLEMENTED],
    ),
    (
        "not_bad_how_about_you",
        [NOT_IMPLEMENTED],
    ),
    # all of the following
    # (
    #     "respond_to_users_feelings",
    #     [NOT_IMPLEMENTED],
    # ),
    # (
    #     "i_can_do_the_following",
    #     [NOT_IMPLEMENTED],
    # ),
    # (
    #     "your_name_is",
    #     [NOT_IMPLEMENTED],
    # ),
    # (
    #     "your_theme_is",
    #     [NOT_IMPLEMENTED],
    # ),
    # (
    #     "sorry_do_not_know_weather",
    #     [NOT_IMPLEMENTED],
    # ),
    # (
    #     "could_not_make_sense_of_that",
    #     [NOT_IMPLEMENTED],
    # ),
    #
    (
        "i_can_help_with_events",
        [NOT_IMPLEMENTED],
    ),
    # cal
    (
        "please_provide_event_details",
        [NOT_IMPLEMENTED],
    ),
    (
        "event_step_1",  # name
        [NOT_IMPLEMENTED],
    ),
    (
        "event_step_2",  # when
        [NOT_IMPLEMENTED],
    ),
    (
        "event_step_3",  # time/allday
        [NOT_IMPLEMENTED],
    ),
    (
        "event_step_4",  # length/end
        [NOT_IMPLEMENTED],
    ),
    (
        "event_step_5",  # location
        [NOT_IMPLEMENTED],
    ),
    (
        "event_step_6",  # confirmation
        [NOT_IMPLEMENTED],
    ),
]


def get_node(id: NodeId):
    for node in NODES:
        if id == node[0]:
            return node
    raise RuntimeError(f"Could not find node with id: {id}")
