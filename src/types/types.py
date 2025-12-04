from typing import Callable, Literal, Tuple, Union, TypedDict


NodeId = str
Intent = str
Token = str
BotMessage = str


class Context(TypedDict):
    node_id: NodeId
    name: Union[str, None]


BotMessageFn = Callable[[list[Token], Context], BotMessage]
NodeIdFn = Callable[[list[Token], Context], NodeId]
EffectFn = Callable[[list[Token], Context], None]


# ML classifiers
ClassMlMeta = tuple[Literal["ml"], Intent, NodeIdFn, BotMessageFn, EffectFn]
# plain Python classifiers
ClassFnMeta = tuple[
    Literal["fn"],
    Callable[
        [list[Token], Context], list[Tuple[float, NodeId, BotMessageFn, EffectFn]]
    ],
]

ClassMeta = Union[ClassMlMeta, ClassFnMeta]

Node = Tuple[NodeId, list[ClassMeta]]
