from typing import TypedDict, Union
from spacy.language import Language


class Context(TypedDict):
    nlp: Language
    name: Union[str, None]
