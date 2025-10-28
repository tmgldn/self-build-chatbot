from nltk.corpus import wordnet


def thesaurus_based_choice(word: str, pos=None):
    if pos is None:
        return word

    def get_first(word, pos):
        syns = []
        for syn in wordnet.synsets(word, pos=pos):
            for lemma in syn.lemmas():
                name = lemma.name()
                syns.append(name)
            if len(syns) > 0:
                break
        return syns[0] if len(syns) > 0 else word

    searched = {}
    search_queue = [word]

    while True:
        next = search_queue.pop(0)
        first = get_first(next, pos)
        searched[next] = first
        if word != first and first not in searched:
            search_queue.append(first)
        else:
            return next
