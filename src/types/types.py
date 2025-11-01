from typing import TypedDict, Union


class Context(TypedDict):
    name: Union[str, None]
    is_debug: bool
