Yes

- permute data to expand training data
- lemmatise
- reduce via synsets
- remove stopwords
- lowercase
- sentiment for response to How are you?
- use (1,2)
- data augmentation for minority classes

- we _should_ allow people to add the same value multiple times if it is necessary - but we shall
  only add this as a last possible fix

---

data augmentation step (do last):

- SMOTE (synthetic examples) for tabular data.
- Synonym replacement
- Back-translation
- Paraphrasing for text data

so then classifying:

1. parse
2. classify proper nouns
3. hard swaps from file
4. unknown word spelling swaps
5. lemmatise
6. remove stopwords
7. ...

No

- separate statements
- don't reset event state - instead cycle back to start and gracefully handle prev values
