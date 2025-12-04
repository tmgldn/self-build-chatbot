from typing import Callable, Tuple
from src.types.types import (
    BotMessageFn,
    ClassMeta,
    Context,
    EffectFn,
    Intent,
    NodeId,
    NodeIdFn,
    Token,
)


def no_effect(_t: list[Token], _c: Context):
    return None


def ml(
    intent: Intent,
    node_id_fn: NodeIdFn,
    bot_message_fn: BotMessageFn,
    effect_fn: EffectFn = no_effect,
) -> ClassMeta:
    return ("ml", intent, node_id_fn, bot_message_fn, effect_fn)


def fn(
    score_func: Callable[
        [list[Token], Context], list[Tuple[float, NodeId, BotMessageFn, EffectFn]]
    ],
) -> ClassMeta:
    return ("fn", score_func)


def goto(node_id: NodeId) -> NodeIdFn:
    def message_fn(_t: list[Token], _c: Context) -> NodeId:
        return node_id

    return message_fn


def say(msg: str) -> BotMessageFn:
    def message_fn(_t: list[Token], _c: Context):
        return msg

    return message_fn
