- **DON'T be offensive anywhere with code/language**
- **DON'T submit something that doesn't run/open/use an irregular format**
- use Python, standard lib, numpy, scipy, scikit-learn (and dependencies), nltk except for nltk.chat
- cite anything I copy paste
- only use NLP taught in lectures/labs

1. intent matching

Classification as a fallback measure.

After lemmatising and removing stop words, common word patterns seem to be an efficient way of
determining the question being asked.

There may be fallback cases though, where common word patterns are not matched, where an intent
classification may help find a more appropriate response for the message.

2. small talk handling

- phatic expression detection
- canned responses to particularly common expressions
- funny responses to the weather (cpu answers with its own temp and the dust situation)
- perhaps include their name in the answer if they use certain name keywords (e.g. name, called, who
  am)

3. discoverability

- also a word referencing capabilities in some way
  - can, able, capable, capability, powers, abilities, tools, superpowers
- maybe template based response and if we detect a clear question we answer than first then
  contextually remove it from the remaining summary

4. question_answering

- search engine model
