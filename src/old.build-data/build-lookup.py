from nltk.corpus import wordnet
from joblib import dump, load


first_synonym_cache = {}


def get_first_synonym(word: str, pos: str) -> str:
    if (word, pos) in first_synonym_cache:
        return first_synonym_cache[(word, pos)]
    syns: list[str] = []
    for syn in wordnet.synsets(word, pos=pos):
        for lemma in syn.lemmas():
            name: str = lemma.name()
            syns.append(name)
        if len(syns) > 0:
            break
    result: str = syns[0] if len(syns) > 0 else word
    first_synonym_cache[(word, pos)] = result
    return result


def thesaurus_chain(word: str, pos: str):
    searched = {}
    search_queue = [word]
    while search_queue:
        next_word = search_queue.pop(0)
        first = get_first_synonym(next_word, pos)
        searched[next_word] = first
        if word != first and first not in searched:
            search_queue.append(first)
        else:
            return next_word


def build_thesaurus_json() -> dict[str, dict[str, str]]:
    thesaurus_dict: dict[str, dict[str, str]] = {}
    words: list[str] = wordnet.words()
    for word in words:
        word_entry = {}
        for pos in ["n", "v", "a", "r"]:
            result = thesaurus_chain(word, pos)
            word_entry[pos] = result
        thesaurus_dict[word] = word_entry
    return thesaurus_dict


dump(build_thesaurus_json(), "data/thesaurus.joblib")
