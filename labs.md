# Python libs and tricks

## NLTK

Use NLTK to download data/models

```python
import nltk
nltk.download('gutenberg')
print(nltk.corpus.gutenberg.fileids())
```

NLTK exposes more of underlying complexity, so better tool for learning. SpaCy for
"industrial-strength NLP," but hides much of this complexity.

## Download file

```python
from urllib import request

url = "http://www.gutenberg.org/files/84/84-0.txt"  # Frankenstein by Mary Wollstonecraft (Godwin) Shelley
content = request.urlopen(url).read().decode('utf8', errors='ignore')
```

## Read file

```python
with open('document.txt', 'r', encoding='utf-8') as f:
    content = f.read()
    print(len(content))  # Prints the length of the text
```

## Read file line by line

```python
with open('document.txt', 'r', encoding='utf-8') as f:
    for line in f:
        print(line)  # Prints the current line
```

## Database

```python
import sqlite3

connection = sqlite3.connect('database.db')
cursor = connection.cursor()

cursor.execute('''
    CREATE TABLE Corpus (
        documentId text,
        documentContent text,
        documentTopic text
    )
''')

cursor.execute("""
    INSERT INTO Corpus VALUES (
        'doc1',
        'This is an example document for the corpus',
        'example'
    )
""")

connection.commit()
connection.close()
```

## HTML

```python
from bs4 import BeautifulSoup

content = BeautifulSoup(htmlString, 'html.parser').get_text()
```

NLTK provides many useful lists of words, including a stop-word list.

```python
import nltk
nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

text = "Artificial intelligence is cool but I am not too keen on Skynet."
text_tokens = word_tokenize(text)
tokens_without_sw = [word.lower() for word in text_tokens if word not in stopwords.words()]
print(tokens_without_sw)
filtered_sentence = (" ").join(tokens_without_sw)
print(filtered_sentence)
```

NLTK also supports counting words for us, including handling case sensitivity.

Also can be used for collocation discovery.

```python
text = nltk.Text(tokens_without_sw)
print(text.count('cool'))  # Counts the number of occurrences of the word 'cool'
```

Inflections (e.g., "cat" vs. "cats", "jumps" vs. "jump") add complexity for machines.

Stemming and lemmatisation reduce the number of unique tokens by removing inflections.

For English, common stemmers include Porter, Snowball, and Lancaster.

```python
from nltk.stem.porter import PorterStemmer
from nltk.stem.snowball import SnowballStemmer
from nltk.tokenize import word_tokenize

p_stemmer = PorterStemmer()
sb_stemmer = SnowballStemmer('english')

sentence = "This is a test sentence, and I am hoping it doesn't get chopped up too much."
print(sentence)
for token in word_tokenize(sentence):
    print(p_stemmer.stem(token))
    print(sb_stemmer.stem(token))
    print("---")
```

Lemmatisation is dictionary-based and slower but more accurate than stemming.

Modern libs like spacy don't even include stemmers.

It requires downloading additional resources:

```python
from nltk.stem.wordnet import WordNetLemmatizer
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('wordnet')

lemmatiser = WordNetLemmatizer()
sentence = "I am writing a few words, and I am hoping they don't get chopped up too much."
print(sentence)
for token in word_tokenize(sentence):
    print(lemmatiser.lemmatize(token))
```

Lemmatisation assumes all words are nouns so has issues with verbs. Can provide the part-of-speech
tag to help with this.

```python
from nltk.stem.wordnet import WordNetLemmatizer
from nltk.tokenize import word_tokenize

nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('universal_tagset')

lemmatiser = WordNetLemmatizer()
sentence = "This is a test sentence, and I am hoping it doesn't get chopped up too much."
post = nltk.pos_tag(word_tokenize(sentence), tagset='universal')
print(post)
```

The output will tag each token with its part of speech. To map these tags for lemmatisation:

```python
posmap = {
    'ADJ': 'a',
    'ADV': 'r',
    'NOUN': 'n',
    'VERB': 'v'
}

post = nltk.pos_tag(word_tokenize(sentence), tagset='universal')
for token in post:
    word = token[0]
    tag = token[1]
    if tag in posmap.keys():
        print(lemmatiser.lemmatize(word, posmap[tag]))
    else:
        print(lemmatiser.lemmatize(word))
    print("---")
```

| Tag  | Meaning     | Example             |
| ---- | ----------- | ------------------- |
| ADJ  | Adjective   | good, bad, hot      |
| ADP  | Adposition  | into, on, of        |
| ADV  | Adverb      | very, really, not   |
| CONJ | Conjunction | and, or, but        |
| DET  | Article     | the, a, every       |
| NOUN | Noun        | apple, dog, car     |
| NUM  | Numeral     | one, 21, fifty five |
| PRT  | Particle    | at, on, out         |
| PRON | Pronoun     | she, he, I          |
| VERB | Verb        | drink, sleep, is    |
| .    | Punctuation | ., !                |
| X    | Other       | boom, ersatz, gr8   |

Python native functions also useful:

| Method            | Functionality                                                             |
| ----------------- | ------------------------------------------------------------------------- |
| `s.find(t)`       | Gets index of first instance of string `t` in `s`, or `-1`                |
| `s.rfind(t)`      | Gets index of last instance of string `t` in `s`, or `-1`                 |
| `s.index(t)`      | Gets index of first instance of string `t` in `s`, or raises `ValueError` |
| `s.rindex(t)`     | Gets index of last instance of string `t` in `s`, or raises `ValueError`  |
| `s.join(text)`    | Combines words of `text` into string using `s` as joining character.      |
| `s.split(t)`      | Splits `s` into list wherever `t` is found.                               |
| `s.splitlines()`  | Splits `s` into list of strings, one per line.                            |
| `s.lower()`       | Gets lowercased version of `s`.                                           |
| `s.upper()`       | Gets an uppercased version of `s`.                                        |
| `s.title()`       | Gets titlecased version of `s`.                                           |
| `s.strip()`       | Gets copy of `s` without leading or trailing whitespace.                  |
| `s.replace(t, u)` | Replaces instances of `t` with `u` in `s`.                                |

## (NLTK) Stopwords list problems

- Problems: Domain irrelevance, removes negations, over-filters.
- Solutions: Customize list, use POS tagging, TF-IDF, or corpus stats.
- Better List: Start with NLTK, add/remove domain terms, keep negations.

## Heuristics

In English

- Nouns: ~28%
- Verbs: ~18%
- Adjectives: ~7%

# Representation/Similarity/Search

## Some more useful libs

- Numpy (for numerical methods and linear algebra, very fast ops on matrices)
- Scipy (for scientific computing)
- joblib for storing large objects (or pickle for smaller)

```python
from joblib import dump, load

dump(someobject, 'filename.joblib')
loaded_object = load('filename.joblib')
```

## Bag of words model

Simplistic representation of documents as multi-sets of ngrams (unigrams, bigrams, etc.)

e.g.

> You will rejoice to hear that no disaster has accompanied the commencement of an enterprise which
> you have regarded with such evil forebodings.

would become (assuming stemming/stopword removal)

| word (stemmed) | frequency |
| -------------- | --------- |
| you            | 2         |
| rejoic         | 1         |
| hear           | 1         |
| disast         | 1         |
| accompani      | 1         |
| commenc        | 1         |
| enterpris      | 1         |
| regard         | 1         |
| evil           | 1         |
| forebod        | 1         |

> Six years have passed since I resolved on my present undertaking. I can, even now, remember the
> hour from which I dedicated myself to this great enterprise.

| Token     | Passage 1 | Passage 2 |
| --------- | --------- | --------- |
| you       | 2         | 0         |
| rejoic    | 1         | 0         |
| hear      | 1         | 0         |
| disast    | 1         | 0         |
| accompani | 1         | 0         |
| commenc   | 1         | 0         |
| enterpris | 1         | 1         |
| regard    | 1         | 0         |
| evil      | 1         | 0         |
| forebod   | 1         | 0         |
| six       | 0         | 1         |
| year      | 0         | 1         |
| pass      | 0         | 1         |
| sinc      | 0         | 1         |
| i         | 0         | 3         |
| resolv    | 0         | 1         |
| present   | 0         | 1         |
| undertak  | 0         | 1         |
| even      | 0         | 1         |
| rememb    | 0         | 1         |
| hour      | 0         | 1         |
| dedic     | 0         | 1         |
| great     | 0         | 1         |

Table above is a **Term-Document** (or Document-Term if inv orientated) matrix.

The bag-of-words model is extremely powerful and standard (excl deep learning methods) way of
analysing text documents.

When encoding different lengths has problems though (for comparison).

The most common term weighting methods are binary weighting, logarithmic weighting, and tf-idf
weighting.

## Binary weighting

Each term _t_ is either present or absent from a document _d_. 0 or 1 for each word.

## Log-frequency weighting

Alternative that does helpfully factor in repetition somewhat.

## TF-IDF

For TF-IDF weighting, each term is weighted using its log frequency multiplied by the inverse
document frequency of that term.

So a term that is present in almost every single document will have a low weight.

Avoids words like "the overpowering more meaningful words.

## Scikit-learn

Scikit-Learn also can tokenise, filter.

Scikit-Learn is good and tends to be a bit easier to work with than NLTK.

Simplest function is `CountVectorizer`, which does tokenising, filtering (stopwords and
low-frequency words), and counting terms in documents.

```python
from urllib import request
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import CountVectorizer

doc_urls = {
    "Russia": "http://www.gutenberg.org/cache/epub/13437/pg13437.txt",
    "France": "http://www.gutenberg.org/cache/epub/10577/pg10577.txt",
    "England": "http://www.gutenberg.org/cache/epub/10135/pg10135.txt",
    "USA": "http://www.gutenberg.org/cache/epub/10947/pg10947.txt",
    "Spain": "http://www.gutenberg.org/cache/epub/9987/pg9987.txt",
    "Scandinavia": "http://www.gutenberg.org/cache/epub/5336/pg5336.txt",
    "Iceland": "http://www.gutenberg.org/cache/epub/5603/pg5603.txt"
}

documents = {}
for country in doc_urls.keys():
    content = request.urlopen(doc_urls[country]).read().decode('utf8', errors='ignore')
    documents[country] = content

all_text = documents.values()
count_vect = CountVectorizer(stop_words=stopwords.words('english'))
X_train_counts = count_vect.fit_transform(all_text)
print(X_train_counts.shape)
```

The `CountVectorizer` can be instantiated with parameters to modify the vocabulary:

- `max_df`: maximum document frequency. Words which appear in more than `max_df` documents will not
  be considered. You can also provide a floating-point number between 0 and 1, in which case it will
  filter based on percentage rather than raw number.
- `min_df`: minimum document frequency. Words which appear in fewer than `min_df` documents will not
  be considered. Similarly to `max_df`, you can provide a float between 0 and 1 to filter by
  percentage.
- `max_features`: the maximum number of terms in the vocabulary (cutting down the words with the
  lowest frequency).
- `vocabulary`: if you want to pre-specify the vocabulary you want to use.
- `binary`: can be `True` or `False`, and determines whether it will count the frequency of terms or
  treat them as binary feature (1 if the term is in the document, 0 otherwise).

e.g. to remove top 10% of documents in terms of document frequency + all terms present in fewer than
5 documents:

```python
count_vect = CountVectorizer(stop_words=stopwords.words('english'), min_df=5, max_df=0.9)
```

e.g. if you wanted to only keep the 1,000 most common unigrams:

```python
count_vect = CountVectorizer(stop_words=stopwords.words('english'), max_features=1000)
```

The `ngram_range` parameter lets you change the tokenisation in order to analyse combinations of
ngrams. A range of `(1, 1)` would be unigrams only, while a range of `(2, 2)` would be bigrams only.

A range of `(1, 2)` would be both unigrams and bigrams. Keep in mind that higher-degree ngrams are
computationally more expensive to compute and store and will make the size of your vocabulary
explode. For example, the following command would yield a vocabulary of size 737,043:

```python
count_vect = CountVectorizer(stop_words=stopwords.words('english'), ngram_range=(1, 4))
```

## To apply IDF

`TfidfTransformer` applies transformations on simple counts of `CountVectorizer`.

- `use_idf`: can be `True` or `False`, and specifies whether the term weights will be transformed
  using their IDF weight
- `smooth_idf`: can be `True` or `False`, and specifies whether the IDF weights will be smoothed
  according to the following formula, which results in an IDF which is not as punitive as the
  standard formula
- `sublinear_tf`: can be `True` or `False`, and specifies whether the term frequency is log-scaled

```python
from sklearn.feature_extraction.text import TfidfTransformer

## assuming the `CountVectorizer` has been applied to existing documents
count_vect = CountVectorizer(stop_words=stopwords.words('english'))
X_train_counts = count_vect.fit_transform(all_text)
tf_transformer = TfidfTransformer(use_idf=True, sublinear_tf=True).fit(X_train_counts)
X_train_tf = tf_transformer.transform(X_train_counts)
print(X_train_tf.shape)
```

Useful tool in combination with Cosine similarity.

## A note about fit, transform, and fit_transform

- fit = fit a model (the vocab)
- transform = return the counts

At training time, both are equivalent. Now when testing the classifiers we will see.

## And stemming/lemmatising?

`CountVectorizer` byo-stemmer, additional argument: `analyzer`.

- `analyzer='word'`: is the default option, and means the features will be word n-grams.
- `analyzer='char'`: means that the features will be character n-grams. For example, "two cats" in
  character bigrams would be `['tw', 'wo', 'o_', '_c', 'ca', 'at', 'ts']`.
- `analyzer='char_wb'`: means that the features will be character n-grams respecting word
  boundaries. For example, "two cats" in character bigrams would be
  `['tw', 'wo', 'ca', 'at', 'ts']`.
- Any callable function: giving it a callable function will make it use it to extract a sequence of
  features from the input.

e.g.

```python
from sklearn.feature_extraction.text import CountVectorizer
from nltk.stem.snowball import PorterStemmer

p_stemmer = PorterStemmer()
analyzer = CountVectorizer().build_analyzer()

def stemmed_words(doc):
    return (p_stemmer.stem(w) for w in analyzer(doc))

stem_vectorizer = CountVectorizer(analyzer=stemmed_words)
print(stem_vectorizer.fit_transform(['This sentence should get seriously mangled in the stemming process, but it is fine.']))
print(stem_vectorizer.get_feature_names_out())
```

Also works with Lemmatiser.

<!-- !!! -->

## The Document-Term Matrix

|           | Term1            | Term2            | Term3            | Term4            |
| --------- | ---------------- | ---------------- | ---------------- | ---------------- |
| Document1 | frequency(t1,d1) | frequency(t2,d1) | frequency(t3,d1) | frequency(t4,d1) |
| Document2 | frequency(t1,d2) | frequency(t2,d2) | frequency(t3,d2) | frequency(t4,d2) |
| Document3 | frequency(t1,d3) | frequency(t2,d3) | frequency(t3,d3) | frequency(t4,d3) |
| Document4 | frequency(t1,d4) | frequency(t2,d4) | frequency(t3,d4) | frequency(t4,d4) |

Can use to compute similarity of a pair of documents. e.g. to cluster, rank, compare.

## How to query for search

When user enters a search query, map to same vector space, i.e. treat as short document.

## The Term-Document Matrix

Instead of which terms appear in a document, it focuses on which documents contain specific term.
This structure is more efficient, especially for large corpora.

## Inverted Index Pattern

- **Efficiency:** Only non-zero entries are stored, saving memory and computational power.
- **Vocabulary:** Acts as a fast-lookup mechanism for terms.
- **Postings Lists:** For each term, a list of documents containing that term is stored, often
  enriched with:
  - **Term Frequency:** Number of times the term appears in a document.
  - **Positional Information:** Word indices where the term appears in the document.

e.g.

| TermId | Term  |
| ------ | ----- |
| t1     | Term1 |
| t2     | Term2 |
| t3     | Term3 |
| t4     | Term4 |

| Term | Doc1             | Doc2             | Doc3             | Doc4             |
| ---- | ---------------- | ---------------- | ---------------- | ---------------- |
| t1   | frequency(t1,d1) | frequency(t1,d2) | frequency(t1,d3) | frequency(t1,d4) |
| t2   | frequency(t2,d1) | frequency(t2,d2) | frequency(t2,d3) | frequency(t2,d4) |
| t3   | frequency(t3,d1) | frequency(t3,d2) | frequency(t3,d3) | frequency(t3,d4) |
| t4   | frequency(t4,d1) | frequency(t4,d2) | frequency(t4,d3) | frequency(t4,d4) |

To process multi-word query (e.g., "rejoice AND enterprise"):

1. Look up term "rejoice" in dictionary to retrieve its postings list.
2. Look up term "enterprise" in dictionary to retrieve its postings list.
3. Compute intersection of the two lists to find documents containing both terms.

implementation

```python
from collections import defaultdict

corpus = {
    'doc1': ['rejoic', 'hear', 'disast', 'enterpris', 'rejoic'],
    'doc2': ['six', 'year', 'great', 'enterpris', 'dedic'],
    'doc3': ['rejoic', 'great', 'disast', 'year']
}

inverted_index = defaultdict(lambda: defaultdict(int))
for doc_id, tokens in corpus.items():
    for token in tokens:
        inverted_index[token][doc_id] += 1

final_index = {term: dict(postings) for term, postings in inverted_index.items()}
```

## Similarity for Relevance

The relevance of a document to a query then approximated by (e.g. cosine) similarity measures

| Term | Doc1             | Doc2             | Doc3             | ... | Query Document  |
| ---- | ---------------- | ---------------- | ---------------- | --- | --------------- |
| t1   | frequency(t1,d1) | frequency(t1,d2) | frequency(t1,d3) | ... | frequency(t1,q) |
| t2   | frequency(t2,d1) | frequency(t2,d2) | frequency(t2,d3) | ... | frequency(t2,q) |
| t3   | frequency(t3,d1) | frequency(t3,d2) | frequency(t3,d3) | ... | frequency(t3,q) |
| t4   | frequency(t4,d1) | frequency(t4,d2) | frequency(t4,d3) | ... | frequency(t4,q) |

```python
from scipy import spatial

query_doc = [1, 2, 0, 0]
document_1 = [2, 4, 0, 0]
sim_1 = 1 - spatial.distance.cosine(query_doc, document_1)

## Or using NumPy:
from numpy import dot
from numpy.linalg import norm

query_doc = [1, 2, 0, 0]
document_1 = [1, 5, 0, 0]
sim_1 = dot(query_doc, document_1) / (norm(query_doc) * norm(document_1))
```

## The Search

- Indexing:
  1. Compute the vocabulary of the corpus.
  2. Compute the term-document matrix.
  3. Apply term weighting techniques.
- Search:
  1. Preprocess the search query.
  2. Map the query to the document collection's vector space.
  3. Apply term weighting to the query tokens.
  4. Compute cosine similarity between the query and each document.
  5. Rank documents by decreasing similarity.

## To read all files in a dir into an obj

```python
import os

document_path = "data"
corpus = {}
for file in os.listdir(document_path):
    filepath = os.path.join(document_path, file)
    with open(filepath, encoding='utf8', errors='ignore', mode='r') as document:
        content = document.read()
        document_id = file
        corpus[document_id] = content
```

## Confidence Threshold and Fallback

- Display a message if no relevant results are found.
- OR... expand the query using:
  - Language models for autocompletion.
  - Semantic resources (synonyms, meronyms, hypo/hypernyms).

## Human Assessment of Relevance

Relevance is typically judged by humans, either as binary (relevant/irrelevant) or graded (e.g., 0
to 2).

At which point we can measure

- Precision: |{relevant docs} ∩ {retrieved docs}| / |{retrieved docs}|
- Recall: |{relevant docs} ∩ {retrieved docs}| / |{relevant docs}|
- Quality metric:
  - DCG_p = rel_1 + Σ (rel_i / log₂(i)) for i from 2 to p
  - NDCG_p = DCG_p / IDCG_p (IDCG_p = the best possible DCG at p for given relevance scores)
    - [sklearn.metrics.ndcg_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.ndcg_score.html)

To get data, some strats:

- **Pooling:** Competitors run evaluation queries and label the union of results.
- **Aggregation:** Documents are labelled based on aggregated decisions.

## Advanced models

Prev methods disregard word order and context.

So they cannot understand the meaning of a text.

Modern deep learning models, esp. Transformer architecture like BERT, were developed to overcome
this challenge.

## Contextual vectors of representation

BERT (Bidirectional Encoder Representations from Transformers) processes text different from
classical Bag-of-Words methods. Instead of looking at words in isolation, it reads entire sequence
in sentence/document at once.

Can generate unique representation for word based on words before/after it.

e.g. BERT generates different vectors for word _"bank"_ in the phrases _"the river bank"_ and _"the
savings bank"_.

Output of BERT model is dense vector (aka an embedding) of fixed size (typically 768 dims).

This represents the meaning of the input text in high-dimensional semantic space. A TF-IDF vector
instead is sparse and has dimension equal to entire vocab size (often in tens of thousands). Each
dimension in BERT contributes to representation of meaning.

The process of using BERT for similarity search is similar to for TF-IDF, with key difference being
method of vector representation. The workflow is generally split into two stages:

1. **Offline indexing**: This is a one-time, computationally intensive process. Each document in the
   entire corpus is passed through a pre-trained BERT model to generate its corresponding dense
   vector embedding. These embeddings are then stored in a database or matrix, indexed by their
   document ID.
2. **Online searching**: When a user provides a query, the same pre-trained BERT model is used to
   convert the query text into its vector embedding. This query vector is then compared against all
   the pre-computed document vectors using cosine similarity:

   similarity(q, d) = (q · d) / (||q|| \* ||d||)

```python
import spacy

## 1. Load a pre-trained SpaCy large model with word vectors
## 'en_core_web_lg' provides word vectors suitable for semantic similarity.
print("Loading model...")
nlp = spacy.load("en_core_web_lg")
print("Model loaded successfully.")

## 2. Define our toy corpus and query
documents = [
    "The tilt of the Earth's axis by about 23.5 degrees is the primary cause for spring, summer, autumn, and winter.",
    "The 23.5-degree slant of our planet's rotational axis relative to its orbital plane is why we experience distinct weather periods.",
    "During the June solstice, the Northern Hemisphere is angled most directly toward the sun, resulting in summer.",
    "Our planet's orbit around the sun is elliptical, a fact often mistaken as the reason for seasons.",
    "Mars also has seasons, but they last much longer than on Earth.",
    "Seasonal changes in weather are a very noticeable reason for people to change their wardrobe.",
    "For our business, the main reason for a successful Q4 is often the holiday shopping season.",
    "Jupiter's massive gravitational pull protects the inner solar system from asteroids.",
    "Ocean tides are primarily caused by the gravitational pull of the moon.",
    "Learning a new programming language is a good reason to start a personal project."
]
query = "What is the main reason for the changing of the seasons?"

## 3. Process the texts with the nlp object
print("\nGenerating embeddings for documents and query...")
query_doc = nlp(query)
document_docs = [nlp(doc) for doc in documents]

## 4. Compute and rank similarity
ranked_results = []
for i, doc in enumerate(document_docs):
    score = query_doc.similarity(doc)
    ranked_results.append((documents[i], score))

## Sort the results by score in descending order
ranked_results.sort(key=lambda x: x[1], reverse=True)

## 5. Display the results
print(f"\n--- Results for query: '{query}' ---\n")
for doc, score in ranked_results:
    print(f"Score: {score:.4f}\tDocument: {doc}")
```

The primary advantage is its ability to perform semantic understanding. Since similarity is
calculated based on meaning (for some convenient definition of meaning) rather than keyword overlap,
a query like _"How tall is the clock tower in London?"_ could successfully match a document that
contains the sentence _"Big Ben stands at a height of 96 metres"_, even though they share no
keywords.

However:

- Generating BERT embeddings is computationally expensive
- typically requires specialised hardware like GPUs for reasonable performance
- especially during offline indexing phase for a large corpus
- some pre-trained BERT models may not suit the task

# Text Classification

## Model Building

The first step is to build a bag-of-words representation using `CountVectorizer` and
`TfidfTransformer` on the training data (`X_train`), which is obtained by splitting the dataset into
training and test sets.

```python
import os
from sklearn.model_selection import train_test_split
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_extraction.text import TfidfTransformer
from sklearn.linear_model import LogisticRegression

# Import all data first
label_dir = {
    "positive": "data/positive",
    "negative": "data/negative"
}

data = []
labels = []
for label in label_dir.keys():
    for file in os.listdir(label_dir[label]):
        filepath = label_dir[label] + os.sep + file
        with open(filepath, encoding='utf8', errors='ignore', mode='r') as review:
            content = review.read()
            data.append(content)
            labels.append(label)

X_train, X_test, y_train, y_test = train_test_split(
    data, labels, stratify=labels, test_size=0.25, random_state=42
)

count_vect = CountVectorizer(stop_words=stopwords.words('english'))
X_train_counts = count_vect.fit_transform(X_train)
tfidf_transformer = TfidfTransformer(use_idf=True, sublinear_tf=True).fit(X_train_counts)
X_train_tf = tfidf_transformer.transform(X_train_counts)
classifier = LogisticRegression(random_state=0).fit(X_train_tf, y_train)
```

- ^
  [Logistic Regression](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression)
- `MLPClassifier`
  [Neural Networks](https://scikit-learn.org/stable/modules/neural_networks_supervised.html)
- `KNeighborsClassifier`
  [Nearest Neighbors](https://scikit-learn.org/stable/modules/neighbors.html#nearest-neighbors-classification)
- `SVC`
  [Support Vector Classifier](https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVC.html#sklearn.svm.SVC)

| Model                       | Strengths                                                | Weaknesses                                                   |
| --------------------------- | -------------------------------------------------------- | ------------------------------------------------------------ |
| **Multinomial Naive Bayes** | Fast, simple, works well with text/categorical data.     | Assumes feature independence; poor with correlated features. |
| **SVM**                     | Effective in high-dimensional spaces; versatile kernels. | Computationally intensive; sensitive to tuning.              |
| **Decision Trees**          | Interpretable, handles non-linear relationships.         | Prone to overfitting; unstable with small data changes.      |

## The Train/Test Paradigm

Needed to ensure generalisable knowledge.

## Data Preparation

```python
from sklearn.model_selection import train_test_split

data = [...]
labels = [...]

X_train, X_test, y_train, y_test = train_test_split(
    data, labels, stratify=labels, test_size=0.25, random_state=1
)
```

- `test_size`: Proportion of data reserved for testing (e.g., 0.25 for 25% test data).
- `stratify`: Ensures the class distribution is preserved in both sets, to avoid bias.
- `random_state`: Fixes the random split for reproducibility.

## K-Fold Cross-Validation

K-fold cross-validation provides robust estimate of model performance by iterating over many
non-overlapping splits.

```python
import numpy as np
from sklearn.datasets import fetch_20newsgroups
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline

# Load dataset
data = fetch_20newsgroups(subset='all', categories=['sci.space', 'comp.graphics'])
X, y = data.data, data.target

# Define classifiers
classifiers = {
    "Multinomial Naive Bayes": MultinomialNB(),
    "Support Vector Machine": SVC(),
    "Random Forest": RandomForestClassifier()
}

# 10-fold cross-validation
kfold = StratifiedKFold(n_splits=10, shuffle=True, random_state=42)

for name, classifier in classifiers.items():
    pipeline = make_pipeline(TfidfVectorizer(stop_words='english'), classifier)
    scores = cross_val_score(pipeline, X, y, cv=kfold, scoring='accuracy')
    print(f"{name}:")
    print("Cross-validation scores:", scores)
    print("Average accuracy:", np.mean(scores))
    print()
```

**Choosing K:**

- Higher K increases computation time but reduces randomness.
- Typical values range from 5 to 20.

Use when:

- You want to tune your model (e.g., pick the best settings).
- You have enough data to split it up.
- You care about avoiding overfitting (when your model memorizes the training data instead of
  learning from it).

## Bootstrapping

Bootstrapping involves resampling the dataset with replacement to estimate performance variability.

```python
import numpy as np
from sklearn.utils import resample
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score

# Load dataset
data = fetch_20newsgroups(subset='all', categories=['sci.space', 'comp.graphics'])
X, y = data.data, data.target

# Define classifiers
classifiers = {
    "Multinomial Naive Bayes": MultinomialNB(),
    "Support Vector Machine": SVC(),
    "Random Forest": RandomForestClassifier()
}

n_iterations = 10
size = int(len(X) * 0.50)  # 50% of the dataset

for name, classifier in classifiers.items():
    scores = []
    for _ in range(n_iterations):
        X_sample, y_sample = resample(X, y, n_samples=size)
        vectorizer = TfidfVectorizer(stop_words='english')
        X_sample_vec = vectorizer.fit_transform(X_sample)
        classifier.fit(X_sample_vec, y_sample)
        X_test_vec = vectorizer.transform(X)
        y_pred = classifier.predict(X_test_vec)
        scores.append(accuracy_score(y, y_pred))
    print(f"{name}:")
    print("Average accuracy:", np.mean(scores))
    print()
```

Use when:

- Your dataset is small, and you want to squeeze out as much insight as possible.
- You want to estimate uncertainty (e.g., confidence intervals) for your model’s performance.
- You’re more interested in the stability of your results than tuning the model.

## Useful Links

- [Scikit-Learn Supervised Learning](https://scikit-learn.org/stable/supervised_learning.html)
- [Skorch (Deep Learning Wrapper)](https://github.com/skorch-dev/skorch) PyTorch (neural net
  training framework) wrapper for scikit-learn
- [NLP Datasets](https://github.com/niderhoff/nlp-datasets)

## Performance metrics

Evaluate performance on unobserved data: our test set and its labels. We use the `accuracy_score`
and `f1_score` methods from `sklearn.metrics` to measure the model's performance.

```python
import os
from sklearn.model_selection import train_test_split
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_extraction.text import TfidfTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix

# Import all data first
label_dir = {
    "positive": "data/positive",
    "negative": "data/negative"
}
data = []
labels = []
for label in label_dir.keys():
    for file in os.listdir(label_dir[label]):
        filepath = label_dir[label] + os.sep + file
        with open(filepath, encoding='utf8', errors='ignore', mode='r') as review:
            content = review.read()
            data.append(content)
            labels.append(label)

X_train, X_test, y_train, y_test = train_test_split(
    data, labels, stratify=labels, test_size=0.25, random_state=42
)

count_vect = CountVectorizer(stop_words=stopwords.words('english'))
X_train_counts = count_vect.fit_transform(X_train)
tfidf_transformer = TfidfTransformer(use_idf=True, sublinear_tf=True).fit(X_train_counts)
X_train_tf = tfidf_transformer.transform(X_train_counts)

clf = LogisticRegression(random_state=0).fit(X_train_tf, y_train)

X_new_counts = count_vect.transform(X_test)
X_new_tfidf = tfidf_transformer.transform(X_new_counts)
predicted = clf.predict(X_new_tfidf)

print(confusion_matrix(y_test, predicted))
print(accuracy_score(y_test, predicted))
print(f1_score(y_test, predicted, pos_label='positive'))
```

Key Observations:

1. We use `transform` (not `fit_transform`) on `X_new_counts` because we fit the TF-IDF scores on
   the training data. We only need to transform the new data using the same weights.
2. The results are stored in the `predicted` variable, allowing us to compute multiple quality
   metrics.

We print three metrics: **confusion matrix**, **accuracy**, and **F1-score**. These tools help
evaluate the classifier's performance.

## Confusion Matrix

The confusion matrix visualises classifier's behaviour.

| Actual / Predicted | Negative | Positive |
| ------------------ | -------- | -------- |
| Negative           | 114      | 11       |
| Positive           | 12       | 113      |

- **True Negatives (TN):** 114
- **False Positives (FP):** 11
- **False Negatives (FN):** 12
- **True Positives (TP):** 113

## Accuracy

Accuracy is defined as:

Accuracy = (TP + TN) / P

- Directly answers: How often is the model correct?
- But sensitive to class imbalance: classifier predicting majority class will have high accuracy but
  not v useful

## F1-Score

F1-Score = 2 \* TP / (2 \* TP + FP + FN)

- Punishes models that ignore one class
- Useful for imbalanced datasets
- But less intuitive than accuracy.

## Visualising

Graphical representations, such as **box plots**, help compare classifiers.

For example, comparing three classifiers (A, B, C) using Seaborn and Matplotlib:

```python
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Artificial data for three classifiers
np.random.seed(10)
data = {
    "Classifier A": np.array([0.75, 0.75, 0.74, 0.92, 0.69, 0.39, 0.85, 0.69, 0.79, 0.68]),
    "Classifier B": np.array([0.34, 0.43, 0.34, 0.24, 0.15, 0.32, 0.43, 0.22, 0.45, 0.44]),
    "Classifier C": np.array([0.13, 0.53, 0.14, 0.13, 0.15, 0.16, 0.18, 0.31, 0.21, 0.41])
}

df = pd.DataFrame(data)
df_long = pd.melt(df, var_name='Classifier', value_name='Accuracy')

sns.boxplot(x='Classifier', y='Accuracy', data=df_long)
plt.title('Cross-Validation Accuracy of Three Classifiers')
plt.ylabel('Accuracy')
plt.xlabel('Classifier')
plt.show()
```

- **Median:** The line inside the box.
- **Interquartile Range (IQR):** The box itself (central 50% of data).
- **Whiskers:** Show the spread of data (excluding outliers).
- **Outliers:** Points outside the whiskers.

An ideal classifier has a **high median** and a **small box**.

## Saving and Loading a Model

Use `pickle` or `joblib` to save and load models:

```python
from joblib import dump, load

dump(some_object, 'filename.joblib')
loaded_object = load('filename.joblib')
```

## Making New Predictions

```python
new_data = ['this is new data, and it is fantastic']
processed_newdata = count_vect.transform(new_data)
processed_newdata = tfidf_transformer.transform(processed_newdata)
print(classifier.predict(processed_newdata))
```

## Tips

- **Data Hunger:** Models with fewer assumptions require more data.
- **Bootstrap a Dataset:** Use data augmentation (e.g., synonym replacement, sentence repetition).
- **Class Imbalance:** Address imbalance with subsampling, oversampling (SMOTE), or cost-sensitive
  learning.
- **Modularise:** Use classifiers as building blocks for complex systems (e.g., chatbots).
- **Debugging:** Treat NLP systems as black boxes. Test with edge cases and validate assumptions.
- Ask assistant about useful datasets, e.g. "Liar, Liar Pants on Fire" (fake news) and "GoEmotions"
  (emotion classification).

# Natural Language Generation

Essential steps of a template-based NLG system: content determination, document structuring,
aggregation, lexical choice, referring expression generation, and realisation.

## Content Determination

What do we put in the text? If we want to talk about the weather, do we put every piece of
weather-related information in it? Obviously not; some selection is required depending on the
communicative goal. We provide a few ways you could implement a content determination system, with
some toy examples in Python.

### Rule and Heuristics-Based Approaches

For these approaches, we set explicit rules and heuristics to decide which pieces of data or facts
should be included. This method often relies on if-then-else conditions that are predefined based on
the application's requirements.

```python
def rule_based_description(car):
    description = ""
    if car['type'] == 'sedan':
        description += "This is a family-friendly car."
    elif car['type'] == 'sports':
        description += "This car is designed for speed and performance."
    return description

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(rule_based_description(car_data))
# Output: This car is designed for speed and performance.
```

We can also apply heuristic rules derived from domain expertise to make slightly more complex
decisions.

```python
def heuristic_description(car):
    description = "This is a {} car.".format(car['colour'])
    if car['horsepower'] > 400:
        description += " It has high horsepower, making it powerful."
    else:
        description += " It has decent performance for its range."
    return description

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(heuristic_description(car_data))
# Output: This is a red car. It has high horsepower, making it powerful.
```

### Data-Driven Methods

Using statistical or machine learning models that have been trained on large datasets to learn the
significance of the pieces of content. These models can prioritise and select content based on
patterns in the training data.

```python
from sklearn.dummy import DummyClassifier

# Example dataset: type, colour, horsepower mapped to a description label
X_train = [['sedan', 'blue', 100], ['sports', 'red', 500], ['SUV', 'black', 300]]
y_train = ['family', 'performance', 'utility']

# Train a dummy classifier for demonstration
model = DummyClassifier(strategy="most_frequent")
model.fit(X_train, y_train)

def data_driven_description(car):
    prediction = model.predict([[car['type'], car['colour'], car['horsepower']]])
    if prediction[0] == 'family':
        return "This is a family-friendly car."
    elif prediction[0] == 'performance':
        return "This car is designed for speed and performance."
    else:
        return "This is a versatile vehicle."

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(data_driven_description(car_data))
# Might output: This car is designed for speed and performance.
```

### User Preferences

In this case, we adapt content determination based on user profiles or feedback.

```python
user_preferences = {
    'colour_interest': 'red',
    'type_preference': 'sports'
}

def user_pref_description(car, preferences):
    description = ""
    if car['colour'] == preferences['colour_interest']:
        description += "This car's colour matches your preference!"
    if car['type'] == preferences['type_preference']:
        description += " It's the type of car you like!"
    return description

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(user_pref_description(car_data, user_preferences))
# Output: This car's colour matches your preference! It's the type of car you like!
```

### Ontologies

Ontologies are structured frameworks that represent knowledge about a specific domain, categorising
entities, and defining relationships between them.

```python
car_ontology = {
    'sports': {'related_terms': ['speed', 'race', 'performance']},
    'SUV': {'related_terms': ['family', 'travel', 'space']}
}

def ontology_description(car, ontology):
    car_type = car['type']
    if car_type in ontology:
        related_terms = ', '.join(ontology[car_type]['related_terms'])
        return f"This {car_type} car is associated with {related_terms}."
    return "Unknown car type."

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(ontology_description(car_data, car_ontology))
# Output: This sports car is associated with speed, race, performance.
```

### Query-Driven Determination

When the NLG system is tied to a query system, content determination can be directly influenced by
the user's query.

```python
user_query = "red powerful cars"

def query_driven_description(car, query):
    description = ""
    if 'red' in query and car['colour'] == 'red':
        description += "The car is red,"
    if 'powerful' in query and car['horsepower'] > 400:
        description += " and it's indeed powerful."
    return description

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(query_driven_description(car_data, user_query))
# Output: The car is red, and it's indeed powerful.
```

### Interactive Systems

Allow users to interactively guide the content determination process.

```python
def interactive_description(car):
    print("What do you want to know about the car?")
    attribute = input("Choose: type, colour, or horsepower: ")
    if attribute in car:
        return f"The car's {attribute} is {car[attribute]}."
    return "That's not a feature I know about."

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(interactive_description(car_data))
```

## Document Structuring

Document structuring focuses on how to organise the output of our system.

### Rule, Heuristics, and Templates

We can use predefined rules or schemas as well as domain-specific heuristics.

```python
def rule_based_structure(city_data):
    report = ""
    if "historical_landmarks" in city_data:
        report += f"Historical Landmarks:\n{city_data['historical_landmarks']}\n\n"
    if "tourist_attractions" in city_data:
        report += f"Tourist Attractions:\n{city_data['tourist_attractions']}\n\n"
    if "restaurants" in city_data:
        report += f"Recommended Restaurants:\n{city_data['restaurants']}"
    return report

city_info = {
    'tourist_attractions': 'Central Park, City Museum',
    'restaurants': 'Bistro Cafe, Riverside Grill',
    'historical_landmarks': 'Old Clock Tower, Heritage Building'
}
print(rule_based_structure(city_info))
```

### Machine Learning

We can also use machine learning and train models on structured documents.

```python
from sklearn.tree import DecisionTreeClassifier
import numpy as np

# Mock dataset: tourist attractions, restaurants, historical landmarks mapped to a sequence
X_train = np.array([
    [1, 0, 1],  # 1 if present, 0 if absent
    [1, 1, 0],
    [0, 1, 1]
])
y_train = [1, 2, 3]  # 1: historical - tourist - restaurant, 2: tourist - restaurant - historical, 3: restaurant - historical - tourist

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

def ml_structure(city_data):
    sequence = model.predict([[
        1 if 'tourist_attractions' in city_data else 0,
        1 if 'restaurants' in city_data else 0,
        1 if 'historical_landmarks' in city_data else 0
    ]])[0]
    sections = {
        1: f"Historical Landmarks:\n{city_data.get('historical_landmarks', '')}",
        2: f"Tourist Attractions:\n{city_data.get('tourist_attractions', '')}",
        3: f"Recommended Restaurants:\n{city_data.get('restaurants', '')}"
    }
    return "\n\n".join([sections[i] for i in range(1, 4) if sequence == i])

print(ml_structure(city_info))
```

### Discourse Models

We can make use of models that understand the conventions of textual coherence.

```python
def discourse_structure(city_data):
    report = f"Welcome to the report on {city_data['name']}.\n\n"
    if "historical_landmarks" in city_data:
        report += f"Historical Landmarks:\n{city_data['historical_landmarks']}\n\n"
    if "tourist_attractions" in city_data:
        report += f"Tourist Attractions:\n{city_data['tourist_attractions']}\n\n"
    report += f"Lastly, when you're hungry, consider visiting:\n{city_data['restaurants']}."
    return report

print(discourse_structure({'name': 'SampleCity', 'historical_landmarks': 'Heritage Building', 'tourist_attractions': 'City Museum', 'restaurants': 'Bistro Cafe'}))
```

### User-Guided Structuring

We could also allow users to define or tweak the structure according to their preferences.

```python
def user_guided_structure(city_data):
    order = input("What order do you prefer? (options: historical_landmarks, tourist_attractions, restaurants, separated by commas): ").split(',')
    report = ""
    for section in order:
        if section in city_data:
            report += f"{section.replace('_', ' ').title()}:\n{city_data[section]}\n\n"
    return report
```

### Graph-Based Methods

We can represent content as nodes in a graph, where edges indicate relationships.

```python
graph_structure = {
    'intro': 'historical_landmarks',
    'historical_landmarks': 'tourist_attractions',
    'tourist_attractions': 'restaurants',
    'restaurants': None  # end
}

def graph_based_structure(city_data, graph):
    report = "Welcome to the city report.\n\n"
    section = 'intro'
    while graph[section]:
        report += f"{graph[section].replace('_', ' ').title()}:\n{city_data[graph[section]]}\n\n"
        section = graph[section]
    return report

print(graph_based_structure(city_info, graph_structure))
```

## Aggregation

Aggregation involves combining separate pieces of information into coherent, grammatically sensible,
and often more concise sentences.

### Syntactic Aggregation

This method merges pieces of information based on the syntactic structures of sentences.

```python
def syntactic_aggregate(sentence1, sentence2):
    subj1, verb1, obj1 = sentence1.split()
    subj2, verb2, obj2 = sentence2.split()
    if subj1 == subj2 and verb1 == verb2:
        return f"{subj1} {verb1} {obj1} and {obj2}."
    else:
        return None

sentence1 = "John plays football."
sentence2 = "John plays basketball."
print(syntactic_aggregate(sentence1[:-1], sentence2[:-1]))
```

### Conceptual Aggregation

This method merges information on the basis of their underlying concepts or meanings.

```python
def aggregate_person_info(facts):
    if not facts:
        return None
    entity_name = facts[0].get('entity')
    if not entity_name:
        return "Information is missing an entity."
    occupation = None
    specialisation = None
    for fact in facts:
        if fact.get('entity') != entity_name:
            continue
        attr = fact.get('attribute')
        val = fact.get('value')
        if attr == 'occupation':
            occupation = val
        elif attr == 'specialisation':
            specialisation = val
    if occupation and specialisation:
        return f"{entity_name} is a {occupation} who specialises in {specialisation}."
    elif occupation:
        return f"{entity_name} is a {occupation}."
    return f"{entity_name} has unknown attributes."

fact_list = [
    {'entity': 'John', 'attribute': 'occupation', 'value': 'software developer'},
    {'entity': 'John', 'attribute': 'specialisation', 'value': 'mobile applications'}
]
print(aggregate_person_info(fact_list))
```

### Knowledge Graph

```python
class KnowledgeGraph:
    def __init__(self):
        self.graph = {}

    def add_relation(self, entity, relation, value):
        if entity not in self.graph:
            self.graph[entity] = {}
        self.graph[entity][relation] = value

    def get_relations(self, entity):
        return self.graph.get(entity, {})

    def get_all_entities(self):
        return self.graph.keys()

def conceptual_aggregate(kg, entity):
    facts = kg.get_relations(entity).copy()
    plans = []
    if 'is-a' in facts and 'specialises-in' in facts:
        plans.append({
            'template': 'profession_with_speciality',
            'entity': entity,
            'profession': facts['is-a'],
            'speciality': facts['specialises-in']
        })
        facts.pop('is-a')
        facts.pop('specialises-in')
    if 'is-a' in facts:
        plans.append({
            'template': 'simple_profession',
            'entity': entity,
            'profession': facts['is-a']
        })
    return plans

def realise_plans(plans):
    sentences = []
    for plan in plans:
        if plan['template'] == 'profession_with_speciality':
            s = f"{plan['entity']} is a {plan['profession']} who specialises in {plan['speciality']}."
            sentences.append(s)
        elif plan['template'] == 'simple_profession':
            s = f"{plan['entity']} is a {plan['profession']}."
            sentences.append(s)
    return sentences

kg = KnowledgeGraph()
kg.add_relation('John', 'is-a', 'software developer')
kg.add_relation('John', 'specialises-in', 'mobile applications')
kg.add_relation('Alice', 'is-a', 'biologist')
kg.add_relation('Carlos', 'is-a', 'data scientist')
kg.add_relation('Carlos', 'specialises-in', 'natural language processing')

all_sentences = []
for entity_name in kg.get_all_entities():
    sentence_plans = conceptual_aggregate(kg, entity_name)
    entity_sentences = realise_plans(sentence_plans)
    all_sentences.extend(entity_sentences)

for s in all_sentences:
    print(s)
```

### Timeframes Aggregation

```python
def aggregate_timeframes(facts):
    fact_map = {}
    final_facts = []
    for fact in facts:
        day = fact.get('day')
        if not day:
            final_facts.append(fact)
            continue
        key = (fact.get('entity'), fact.get('attribute'), fact.get('value'))
        if key not in fact_map:
            fact_map[key] = set()
        fact_map[key].add(day)
    for (entity, attr, val), days in fact_map.items():
        if 'Saturday' in days and 'Sunday' in days:
            final_facts.append({
                'entity': entity,
                'attribute': attr,
                'value': val,
                'timeframe': 'weekend'
            })
            days.discard('Saturday')
            days.discard('Sunday')
        for day in days:
            final_facts.append({
                'entity': entity,
                'attribute': attr,
                'value': val,
                'day': day
            })
    return final_facts

def realise_facts(fact_list):
    sentences = []
    for fact in fact_list:
        entity = fact.get('entity')
        value = fact.get('value')
        if fact.get('timeframe') == 'weekend':
            sentence = f"{entity} is {value} on the weekend"
            sentences.append(sentence)
        elif fact.get('day'):
            day = fact.get('day')
            sentence = f"{entity} is {value} on {day}"
            sentences.append(sentence)
    return [s.capitalize() + "." for s in sentences]

input_facts = [
    {'entity': 'The shop', 'attribute': 'status', 'value': 'open', 'day': 'Saturday'},
    {'entity': 'The shop', 'attribute': 'status', 'value': 'open', 'day': 'Sunday'},
    {'entity': 'The shop', 'attribute': 'status', 'value': 'closed', 'day': 'Monday'}
]

aggregated_facts = aggregate_timeframes(input_facts)
output_sentences = realise_facts(aggregated_facts)

for s in output_sentences:
    print(s)
```

## Lexical Choice

During the lexical choice step, appropriate words or phrases are chosen to convey a specific
meaning, sentiment, style, or tone.

### Rule-Based Methods

```python
def rule_based_choice(context):
    rules = {
        "greeting": "Hello",
        "farewell": "Goodbye",
        "thank": "Thank you"
    }
    return rules.get(context, "Unknown")

print(rule_based_choice("greeting"))
```

### Thesaurus-Based Methods

```python
import nltk
from nltk.corpus import wordnet

nltk.download('wordnet')

def thesaurus_based_choice(word):
    synonyms = []
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.append(lemma.name())
    synonyms = list(set(synonyms))
    if word in synonyms:
        synonyms.remove(word)
    return synonyms[0] if synonyms else word

print(thesaurus_based_choice("happy"))
```

### Statistical Methods

```python
corpus = "I love programming. I love Python. I hate errors."

def bigram_choice(word):
    words = corpus.split()
    bigrams = [(words[i], words[i + 1]) for i in range(len(words) - 1)]
    choices = [b[1] for b in bigrams if b[0] == word]
    return max(set(choices), key=choices.count) if choices else None

print(bigram_choice("I"))
```

### Machine Learning Approaches

```python
from transformers import GPT2LMHeadModel, GPT2Tokenizer

tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
model = GPT2LMHeadModel.from_pretrained("gpt2-medium")

def ml_choice(partial_text):
    inputs = tokenizer.encode(partial_text, return_tensors="pt")
    outputs = model.generate(inputs, max_length=inputs.shape[1] + 1, do_sample=False)
    decoded = tokenizer.decode(outputs[0])
    return decoded.split()[-1]

print(ml_choice("Machine learning is a"))
```

### User Feedback

```python
suggestions = {
    "food": ["apple", "banana", "cherry"],
    "vehicle": ["car", "bike", "bus"]
}

def feedback_choice(topic):
    print(f"Suggested word for {topic}: {suggestions[topic][0]}")
    feedback = input("Is this okay? (yes/no): ")
    if feedback == "yes":
        return suggestions[topic][0]
    else:
        return suggestions[topic][1]

print(feedback_choice("food"))
```

## Referring Expression Generation

Referring Expression Generation (REG) is a subtask of NLG focused on determining how to refer to
entities in a way that they can be unambiguously recognised.

```python
def generate_referring_expression(target_entity, context):
    distractors = [e for e in context if e != target_entity]
    description = {}
    attributes_order = ["specialisation", "company", "years_of_experience"]
    for attr in attributes_order:
        if not distractors:
            break
        value = target_entity[attr]
        distractors_with_property = [d for d in distractors if d[attr] == value]
        if len(distractors_with_property) < len(distractors):
            description[attr] = value
            distractors = distractors_with_property
    return description

def realise_expression(properties):
    if not properties:
        return "The developer."
    phrase_map = {
        "specialisation": "who specialises in {value}",
        "company": "who works at {value}",
        "years_of_experience": "who has {value} years of experience"
    }
    phrases = []
    for attr, value in properties.items():
        if attr in phrase_map:
            phrases.append(phrase_map[attr].format(value=value))
    if not phrases:
        return "The developer with unstated properties."
    base = "The developer"
    if len(phrases) == 1:
        return base + phrases[0] + "."
    for i in range(1, len(phrases)):
        phrases[i] = phrases[i].replace("who", "")
    return base + " and".join(phrases) + "."

developers = [
    {"name": "Alice", "specialisation": "mobile apps", "years_of_experience": 5, "company": "TechCorp"},
    {"name": "Bob", "specialisation": "web development", "years_of_experience": 3, "company": "WebSoft"},
    {"name": "Dominic", "specialisation": "robotics", "years_of_experience": 10, "company": "CMS"},
    {"name": "Dana", "specialisation": "embedded systems", "years_of_experience": 10, "company": "HardwareTech"},
]

developer_to_refer = {"name": "Dominic", "specialisation": "robotics", "years_of_experience": 7, "company": "CMS"}
properties = generate_referring_expression(developer_to_refer, developers)
sentence = realise_expression(properties)
print(sentence)
```

## Realisation

The realisation stage is the final step in the NLG process, where structured intermediate
representations are transformed into coherent, grammatically correct, and fluent natural language
text.

```python
developers = [
    {"subject": "Alice", "verb": "work", "duration": 5, "field": "mobile apps", "languages": ["Java", "Kotlin"], "company": "TechCorp", "location": "at"},
    {"subject": "Bob", "verb": "specialise", "duration": 3, "field": "web development", "languages": ["JavaScript", "React"], "company": "WebSoft", "location": "with"},
    {"subject": "Charlie", "verb": "work", "duration": 7, "field": "mobile apps", "languages": ["Swift"], "company": "TechCorp", "location": "at"},
]

def realise(developer):
    if developer["verb"] == "work" and developer["duration"] > 1:
        verb_form = "has worked"
    elif developer["verb"] == "specialise" and developer["duration"] > 1:
        verb_form = "has specialised"
    else:
        verb_form = developer["verb"]
    if len(developer["languages"]) > 1:
        languages = ', '.join(developer["languages"][:-1]) + ' and ' + developer["languages"][-1]
    else:
        languages = developer["languages"][0]
    if developer["location"] == "at":
        sentence = f"{developer['subject']} {verb_form} for {developer['duration']} years in {developer['field']} at {developer['company']} and is proficient in {languages}."
    else:
        sentence = f"{developer['subject']} {verb_form} for {developer['duration']} years in {developer['field']} with {developer['company']} and knows {languages}."
    return sentence

for developer in developers:
    bio = realise(developer)
    print(bio)
```

## Putting It All Together

```python
developers = [
    {
        "name": "Alice",
        "role": "Senior Developer",
        "experience": 5,
        "education": {"degree": "MSc in Computer Science", "university": "Imperial College London"},
        "expertise": "mobile apps",
        "tech_stack": [{"language": "Java", "proficiency": "expert"}, {"language": "Kotlin", "proficiency": "intermediate"}],
        "past_employers": ["MobiTech", "AppStart"],
        "current_project": {"name": "MobileBank", "description": "A next-gen mobile banking solution."},
        "accolades": ["Best Mobile App Developer 2022", "Tech Innovator Award 2021"],
        "hobbies": ["photography", "cycling"]
    },
    {
        "name": "Bob",
        "role": "Frontend Developer",
        "experience": 3,
        "education": {"degree": "BSc in Software Engineering", "university": "University of Manchester"},
        "expertise": "web development",
        "tech_stack": [{"language": "JavaScript", "proficiency": "expert"}, {"language": "React", "proficiency": "advanced"}],
        "past_employers": ["WebGenius", "SiteMakers"],
        "current_project": {"name": "WebStore", "description": "A comprehensive e-commerce platform."},
        "accolades": ["Web Developer of the Year 2020"],
        "hobbies": ["painting", "chess"]
    }
]

def content_determination(dev):
    return dev

def document_structuring(dev):
    return {
        "introduction": [dev['name'], dev['role'], dev['experience'], dev['education']],
        "skills": [dev['expertise'], dev['tech_stack']],
        "experience": [dev['past_employers'], dev['accolades']],
        "current_work": [dev['current_project']],
        "personal": [dev['hobbies']]
    }

def aggregation(structured_dev):
    aggregated_data = {}
    aggregated_data["introduction"] = f"{structured_dev['introduction'][0]}, a {structured_dev['introduction'][1]} with {structured_dev['introduction'][2]} years of experience, graduated with a {structured_dev['introduction'][3]['degree']} from {structured_dev['introduction'][3]['university']}."
    tech_stack = ', '.join([f"{t['language']} ({t['proficiency']})" for t in structured_dev["skills"][1]])
    aggregated_data["skills"] = f"Specialising in {structured_dev['skills'][0]}, they are proficient in {tech_stack}."
    past_employers = ', '.join(structured_dev['experience'][0])
    accolades = ', '.join(structured_dev['experience'][1])
    aggregated_data["experience"] = f"Having previously worked at {past_employers}, they have been awarded with {accolades}."
    project = structured_dev['current_work'][0]
    aggregated_data["current_work"] = f"Currently, they're involved in the project '{project['name']}', which is described as: {project['description']}."
    hobbies = ', '.join(structured_dev['personal'][0][:-1]) + ' and ' + structured_dev['personal'][0][-1]
    aggregated_data["personal"] = f"Outside of professional life, their interests include {hobbies}."
    return aggregated_data

def lexical_choice(aggregated_dev):
    text = aggregated_dev["skills"].replace("proficient", "skilled")
    aggregated_dev["skills"] = text
    return aggregated_dev

def referring_expression(aggregated_dev):
    intro = aggregated_dev["introduction"].replace(aggregated_dev['name'], f"{aggregated_dev['name']} (hereinafter referred to as the developer)")
    pronoun = 'they'
    possessive_pronoun = 'their'
    skills = aggregated_dev["skills"].replace(aggregated_dev['name'], pronoun)
    experience = aggregated_dev["experience"].replace(aggregated_dev['name'], pronoun)
    current_work = aggregated_dev["current_work"].replace(aggregated_dev['name'], pronoun)
    if pronoun == 'they':
        current_work = current_work.replace('has', 'have')
    if any(employer in aggregated_dev["current_work"] for employer in aggregated_dev["experience"][0]):
        current_work = current_work.replace("Currently", f"Following {possessive_pronoun} tenure at {', '.join(aggregated_dev['experience'][0])}")
    personal = aggregated_dev["personal"]
    if 'coding' in personal:
        personal = personal.replace('coding', 'this activity')
    referred_content = {
        "introduction": intro,
        "skills": skills,
        "experience": experience,
        "current_work": current_work,
        "personal": personal
    }
    return referred_content

def realisation(lexical_dev):
    intro = lexical_dev["introduction"]
    skills = "Delving into technicalities, " + lexical_dev["skills"]
    experience = lexical_dev["experience"].replace(", they have", ". Additionally, they have")
    current_work = "On the present front, " + lexical_dev["current_work"]
    personal = "When away from the code, " + lexical_dev["personal"]
    return f"{intro} {skills} {experience} {current_work} {personal}"

for dev in developers:
    content = content_determination(dev)
    structured = document_structuring(content)
    aggregated = aggregation(structured)
    lexically_enriched = lexical_choice(aggregated)
    referred = referring_expression(lexically_enriched)
    final_output = realisation(referred)
    print(final_output, "\n")
```

# Natural Language Generation

Essential steps of a template-based NLG system: content determination, document structuring,
aggregation, lexical choice, referring expression generation, and realisation.

## Content Determination

What do we put in the text? If we want to talk about the weather, do we put every piece of
weather-related information in it? Obviously not; some selection is required depending on the
communicative goal. We provide a few ways you could implement a content determination system, with
some toy examples in Python.

### Rule and Heuristics-Based Approaches

For these approaches, we set explicit rules and heuristics to decide which pieces of data or facts
should be included. This method often relies on if-then-else conditions that are predefined based on
the application's requirements.

```python
def rule_based_description(car):
    description = ""
    if car['type'] == 'sedan':
        description += "This is a family-friendly car."
    elif car['type'] == 'sports':
        description += "This car is designed for speed and performance."
    return description

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(rule_based_description(car_data))
# Output: This car is designed for speed and performance.
```

We can also apply heuristic rules derived from domain expertise to make slightly more complex
decisions.

```python
def heuristic_description(car):
    description = "This is a {} car.".format(car['colour'])
    if car['horsepower'] > 400:
        description += " It has high horsepower, making it powerful."
    else:
        description += " It has decent performance for its range."
    return description

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(heuristic_description(car_data))
# Output: This is a red car. It has high horsepower, making it powerful.
```

### Data-Driven Methods

Using statistical or machine learning models that have been trained on large datasets to learn the
significance of the pieces of content. These models can prioritise and select content based on
patterns in the training data.

```python
from sklearn.dummy import DummyClassifier

# Example dataset: type, colour, horsepower mapped to a description label
X_train = [['sedan', 'blue', 100], ['sports', 'red', 500], ['SUV', 'black', 300]]
y_train = ['family', 'performance', 'utility']

# Train a dummy classifier for demonstration
model = DummyClassifier(strategy="most_frequent")
model.fit(X_train, y_train)

def data_driven_description(car):
    prediction = model.predict([[car['type'], car['colour'], car['horsepower']]])
    if prediction[0] == 'family':
        return "This is a family-friendly car."
    elif prediction[0] == 'performance':
        return "This car is designed for speed and performance."
    else:
        return "This is a versatile vehicle."

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(data_driven_description(car_data))
# Might output: This car is designed for speed and performance.
```

### User Preferences

In this case, we adapt content determination based on user profiles or feedback.

```python
user_preferences = {
    'colour_interest': 'red',
    'type_preference': 'sports'
}

def user_pref_description(car, preferences):
    description = ""
    if car['colour'] == preferences['colour_interest']:
        description += "This car's colour matches your preference!"
    if car['type'] == preferences['type_preference']:
        description += " It's the type of car you like!"
    return description

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(user_pref_description(car_data, user_preferences))
# Output: This car's colour matches your preference! It's the type of car you like!
```

### Ontologies

Ontologies are structured frameworks that represent knowledge about a specific domain, categorising
entities, and defining relationships between them.

```python
car_ontology = {
    'sports': {'related_terms': ['speed', 'race', 'performance']},
    'SUV': {'related_terms': ['family', 'travel', 'space']}
}

def ontology_description(car, ontology):
    car_type = car['type']
    if car_type in ontology:
        related_terms = ', '.join(ontology[car_type]['related_terms'])
        return f"This {car_type} car is associated with {related_terms}."
    return "Unknown car type."

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(ontology_description(car_data, car_ontology))
# Output: This sports car is associated with speed, race, performance.
```

### Query-Driven Determination

When the NLG system is tied to a query system, content determination can be directly influenced by
the user's query.

```python
user_query = "red powerful cars"

def query_driven_description(car, query):
    description = ""
    if 'red' in query and car['colour'] == 'red':
        description += "The car is red,"
    if 'powerful' in query and car['horsepower'] > 400:
        description += " and it's indeed powerful."
    return description

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(query_driven_description(car_data, user_query))
# Output: The car is red, and it's indeed powerful.
```

### Interactive Systems

Allow users to interactively guide the content determination process.

```python
def interactive_description(car):
    print("What do you want to know about the car?")
    attribute = input("Choose: type, colour, or horsepower: ")
    if attribute in car:
        return f"The car's {attribute} is {car[attribute]}."
    return "That's not a feature I know about."

car_data = {'type': 'sports', 'colour': 'red', 'horsepower': 500}
print(interactive_description(car_data))
```

## Document Structuring

Document structuring focuses on how to organise the output of our system.

### Rule, Heuristics, and Templates

We can use predefined rules or schemas as well as domain-specific heuristics.

```python
def rule_based_structure(city_data):
    report = ""
    if "historical_landmarks" in city_data:
        report += f"Historical Landmarks:\n{city_data['historical_landmarks']}\n\n"
    if "tourist_attractions" in city_data:
        report += f"Tourist Attractions:\n{city_data['tourist_attractions']}\n\n"
    if "restaurants" in city_data:
        report += f"Recommended Restaurants:\n{city_data['restaurants']}"
    return report

city_info = {
    'tourist_attractions': 'Central Park, City Museum',
    'restaurants': 'Bistro Cafe, Riverside Grill',
    'historical_landmarks': 'Old Clock Tower, Heritage Building'
}
print(rule_based_structure(city_info))
```

### Machine Learning

We can also use machine learning and train models on structured documents.

```python
from sklearn.tree import DecisionTreeClassifier
import numpy as np

# Mock dataset: tourist attractions, restaurants, historical landmarks mapped to a sequence
X_train = np.array([
    [1, 0, 1],  # 1 if present, 0 if absent
    [1, 1, 0],
    [0, 1, 1]
])
y_train = [1, 2, 3]  # 1: historical - tourist - restaurant, 2: tourist - restaurant - historical, 3: restaurant - historical - tourist

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

def ml_structure(city_data):
    sequence = model.predict([[
        1 if 'tourist_attractions' in city_data else 0,
        1 if 'restaurants' in city_data else 0,
        1 if 'historical_landmarks' in city_data else 0
    ]])[0]
    sections = {
        1: f"Historical Landmarks:\n{city_data.get('historical_landmarks', '')}",
        2: f"Tourist Attractions:\n{city_data.get('tourist_attractions', '')}",
        3: f"Recommended Restaurants:\n{city_data.get('restaurants', '')}"
    }
    return "\n\n".join([sections[i] for i in range(1, 4) if sequence == i])

print(ml_structure(city_info))
```

### Discourse Models

We can make use of models that understand the conventions of textual coherence.

```python
def discourse_structure(city_data):
    report = f"Welcome to the report on {city_data['name']}.\n\n"
    if "historical_landmarks" in city_data:
        report += f"Historical Landmarks:\n{city_data['historical_landmarks']}\n\n"
    if "tourist_attractions" in city_data:
        report += f"Tourist Attractions:\n{city_data['tourist_attractions']}\n\n"
    report += f"Lastly, when you're hungry, consider visiting:\n{city_data['restaurants']}."
    return report

print(discourse_structure({'name': 'SampleCity', 'historical_landmarks': 'Heritage Building', 'tourist_attractions': 'City Museum', 'restaurants': 'Bistro Cafe'}))
```

### User-Guided Structuring

We could also allow users to define or tweak the structure according to their preferences.

```python
def user_guided_structure(city_data):
    order = input("What order do you prefer? (options: historical_landmarks, tourist_attractions, restaurants, separated by commas): ").split(',')
    report = ""
    for section in order:
        if section in city_data:
            report += f"{section.replace('_', ' ').title()}:\n{city_data[section]}\n\n"
    return report
```

### Graph-Based Methods

We can represent content as nodes in a graph, where edges indicate relationships.

```python
graph_structure = {
    'intro': 'historical_landmarks',
    'historical_landmarks': 'tourist_attractions',
    'tourist_attractions': 'restaurants',
    'restaurants': None  # end
}

def graph_based_structure(city_data, graph):
    report = "Welcome to the city report.\n\n"
    section = 'intro'
    while graph[section]:
        report += f"{graph[section].replace('_', ' ').title()}:\n{city_data[graph[section]]}\n\n"
        section = graph[section]
    return report

print(graph_based_structure(city_info, graph_structure))
```

## Aggregation

Aggregation involves combining separate pieces of information into coherent, grammatically sensible,
and often more concise sentences.

### Syntactic Aggregation

This method merges pieces of information based on the syntactic structures of sentences.

```python
def syntactic_aggregate(sentence1, sentence2):
    subj1, verb1, obj1 = sentence1.split()
    subj2, verb2, obj2 = sentence2.split()
    if subj1 == subj2 and verb1 == verb2:
        return f"{subj1} {verb1} {obj1} and {obj2}."
    else:
        return None

sentence1 = "John plays football."
sentence2 = "John plays basketball."
print(syntactic_aggregate(sentence1[:-1], sentence2[:-1]))
```

### Conceptual Aggregation

This method merges information on the basis of their underlying concepts or meanings.

```python
def aggregate_person_info(facts):
    if not facts:
        return None
    entity_name = facts[0].get('entity')
    if not entity_name:
        return "Information is missing an entity."
    occupation = None
    specialisation = None
    for fact in facts:
        if fact.get('entity') != entity_name:
            continue
        attr = fact.get('attribute')
        val = fact.get('value')
        if attr == 'occupation':
            occupation = val
        elif attr == 'specialisation':
            specialisation = val
    if occupation and specialisation:
        return f"{entity_name} is a {occupation} who specialises in {specialisation}."
    elif occupation:
        return f"{entity_name} is a {occupation}."
    return f"{entity_name} has unknown attributes."

fact_list = [
    {'entity': 'John', 'attribute': 'occupation', 'value': 'software developer'},
    {'entity': 'John', 'attribute': 'specialisation', 'value': 'mobile applications'}
]
print(aggregate_person_info(fact_list))
```

### Knowledge Graph

```python
class KnowledgeGraph:
    def __init__(self):
        self.graph = {}

    def add_relation(self, entity, relation, value):
        if entity not in self.graph:
            self.graph[entity] = {}
        self.graph[entity][relation] = value

    def get_relations(self, entity):
        return self.graph.get(entity, {})

    def get_all_entities(self):
        return self.graph.keys()

def conceptual_aggregate(kg, entity):
    facts = kg.get_relations(entity).copy()
    plans = []
    if 'is-a' in facts and 'specialises-in' in facts:
        plans.append({
            'template': 'profession_with_speciality',
            'entity': entity,
            'profession': facts['is-a'],
            'speciality': facts['specialises-in']
        })
        facts.pop('is-a')
        facts.pop('specialises-in')
    if 'is-a' in facts:
        plans.append({
            'template': 'simple_profession',
            'entity': entity,
            'profession': facts['is-a']
        })
    return plans

def realise_plans(plans):
    sentences = []
    for plan in plans:
        if plan['template'] == 'profession_with_speciality':
            s = f"{plan['entity']} is a {plan['profession']} who specialises in {plan['speciality']}."
            sentences.append(s)
        elif plan['template'] == 'simple_profession':
            s = f"{plan['entity']} is a {plan['profession']}."
            sentences.append(s)
    return sentences

kg = KnowledgeGraph()
kg.add_relation('John', 'is-a', 'software developer')
kg.add_relation('John', 'specialises-in', 'mobile applications')
kg.add_relation('Alice', 'is-a', 'biologist')
kg.add_relation('Carlos', 'is-a', 'data scientist')
kg.add_relation('Carlos', 'specialises-in', 'natural language processing')

all_sentences = []
for entity_name in kg.get_all_entities():
    sentence_plans = conceptual_aggregate(kg, entity_name)
    entity_sentences = realise_plans(sentence_plans)
    all_sentences.extend(entity_sentences)

for s in all_sentences:
    print(s)
```

### Timeframes Aggregation

```python
def aggregate_timeframes(facts):
    fact_map = {}
    final_facts = []
    for fact in facts:
        day = fact.get('day')
        if not day:
            final_facts.append(fact)
            continue
        key = (fact.get('entity'), fact.get('attribute'), fact.get('value'))
        if key not in fact_map:
            fact_map[key] = set()
        fact_map[key].add(day)
    for (entity, attr, val), days in fact_map.items():
        if 'Saturday' in days and 'Sunday' in days:
            final_facts.append({
                'entity': entity,
                'attribute': attr,
                'value': val,
                'timeframe': 'weekend'
            })
            days.discard('Saturday')
            days.discard('Sunday')
        for day in days:
            final_facts.append({
                'entity': entity,
                'attribute': attr,
                'value': val,
                'day': day
            })
    return final_facts

def realise_facts(fact_list):
    sentences = []
    for fact in fact_list:
        entity = fact.get('entity')
        value = fact.get('value')
        if fact.get('timeframe') == 'weekend':
            sentence = f"{entity} is {value} on the weekend"
            sentences.append(sentence)
        elif fact.get('day'):
            day = fact.get('day')
            sentence = f"{entity} is {value} on {day}"
            sentences.append(sentence)
    return [s.capitalize() + "." for s in sentences]

input_facts = [
    {'entity': 'The shop', 'attribute': 'status', 'value': 'open', 'day': 'Saturday'},
    {'entity': 'The shop', 'attribute': 'status', 'value': 'open', 'day': 'Sunday'},
    {'entity': 'The shop', 'attribute': 'status', 'value': 'closed', 'day': 'Monday'}
]

aggregated_facts = aggregate_timeframes(input_facts)
output_sentences = realise_facts(aggregated_facts)

for s in output_sentences:
    print(s)
```

## Lexical Choice

During the lexical choice step, appropriate words or phrases are chosen to convey a specific
meaning, sentiment, style, or tone.

### Rule-Based Methods

```python
def rule_based_choice(context):
    rules = {
        "greeting": "Hello",
        "farewell": "Goodbye",
        "thank": "Thank you"
    }
    return rules.get(context, "Unknown")

print(rule_based_choice("greeting"))
```

### Thesaurus-Based Methods

```python
import nltk
from nltk.corpus import wordnet

nltk.download('wordnet')

def thesaurus_based_choice(word):
    synonyms = []
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.append(lemma.name())
    synonyms = list(set(synonyms))
    if word in synonyms:
        synonyms.remove(word)
    return synonyms[0] if synonyms else word

print(thesaurus_based_choice("happy"))
```

### Statistical Methods

```python
corpus = "I love programming. I love Python. I hate errors."

def bigram_choice(word):
    words = corpus.split()
    bigrams = [(words[i], words[i + 1]) for i in range(len(words) - 1)]
    choices = [b[1] for b in bigrams if b[0] == word]
    return max(set(choices), key=choices.count) if choices else None

print(bigram_choice("I"))
```

### Machine Learning Approaches

```python
from transformers import GPT2LMHeadModel, GPT2Tokenizer

tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
model = GPT2LMHeadModel.from_pretrained("gpt2-medium")

def ml_choice(partial_text):
    inputs = tokenizer.encode(partial_text, return_tensors="pt")
    outputs = model.generate(inputs, max_length=inputs.shape[1] + 1, do_sample=False)
    decoded = tokenizer.decode(outputs[0])
    return decoded.split()[-1]

print(ml_choice("Machine learning is a"))
```

### User Feedback

```python
suggestions = {
    "food": ["apple", "banana", "cherry"],
    "vehicle": ["car", "bike", "bus"]
}

def feedback_choice(topic):
    print(f"Suggested word for {topic}: {suggestions[topic][0]}")
    feedback = input("Is this okay? (yes/no): ")
    if feedback == "yes":
        return suggestions[topic][0]
    else:
        return suggestions[topic][1]

print(feedback_choice("food"))
```

## Referring Expression Generation

Referring Expression Generation (REG) is a subtask of NLG focused on determining how to refer to
entities in a way that they can be unambiguously recognised.

```python
def generate_referring_expression(target_entity, context):
    distractors = [e for e in context if e != target_entity]
    description = {}
    attributes_order = ["specialisation", "company", "years_of_experience"]
    for attr in attributes_order:
        if not distractors:
            break
        value = target_entity[attr]
        distractors_with_property = [d for d in distractors if d[attr] == value]
        if len(distractors_with_property) < len(distractors):
            description[attr] = value
            distractors = distractors_with_property
    return description

def realise_expression(properties):
    if not properties:
        return "The developer."
    phrase_map = {
        "specialisation": "who specialises in {value}",
        "company": "who works at {value}",
        "years_of_experience": "who has {value} years of experience"
    }
    phrases = []
    for attr, value in properties.items():
        if attr in phrase_map:
            phrases.append(phrase_map[attr].format(value=value))
    if not phrases:
        return "The developer with unstated properties."
    base = "The developer"
    if len(phrases) == 1:
        return base + phrases[0] + "."
    for i in range(1, len(phrases)):
        phrases[i] = phrases[i].replace("who", "")
    return base + " and".join(phrases) + "."

developers = [
    {"name": "Alice", "specialisation": "mobile apps", "years_of_experience": 5, "company": "TechCorp"},
    {"name": "Bob", "specialisation": "web development", "years_of_experience": 3, "company": "WebSoft"},
    {"name": "Dominic", "specialisation": "robotics", "years_of_experience": 10, "company": "CMS"},
    {"name": "Dana", "specialisation": "embedded systems", "years_of_experience": 10, "company": "HardwareTech"},
]

developer_to_refer = {"name": "Dominic", "specialisation": "robotics", "years_of_experience": 7, "company": "CMS"}
properties = generate_referring_expression(developer_to_refer, developers)
sentence = realise_expression(properties)
print(sentence)
```

## Realisation

The realisation stage is the final step in the NLG process, where structured intermediate
representations are transformed into coherent, grammatically correct, and fluent natural language
text.

```python
developers = [
    {"subject": "Alice", "verb": "work", "duration": 5, "field": "mobile apps", "languages": ["Java", "Kotlin"], "company": "TechCorp", "location": "at"},
    {"subject": "Bob", "verb": "specialise", "duration": 3, "field": "web development", "languages": ["JavaScript", "React"], "company": "WebSoft", "location": "with"},
    {"subject": "Charlie", "verb": "work", "duration": 7, "field": "mobile apps", "languages": ["Swift"], "company": "TechCorp", "location": "at"},
]

def realise(developer):
    if developer["verb"] == "work" and developer["duration"] > 1:
        verb_form = "has worked"
    elif developer["verb"] == "specialise" and developer["duration"] > 1:
        verb_form = "has specialised"
    else:
        verb_form = developer["verb"]
    if len(developer["languages"]) > 1:
        languages = ', '.join(developer["languages"][:-1]) + ' and ' + developer["languages"][-1]
    else:
        languages = developer["languages"][0]
    if developer["location"] == "at":
        sentence = f"{developer['subject']} {verb_form} for {developer['duration']} years in {developer['field']} at {developer['company']} and is proficient in {languages}."
    else:
        sentence = f"{developer['subject']} {verb_form} for {developer['duration']} years in {developer['field']} with {developer['company']} and knows {languages}."
    return sentence

for developer in developers:
    bio = realise(developer)
    print(bio)
```

## Putting It All Together

```python
developers = [
    {
        "name": "Alice",
        "role": "Senior Developer",
        "experience": 5,
        "education": {"degree": "MSc in Computer Science", "university": "Imperial College London"},
        "expertise": "mobile apps",
        "tech_stack": [{"language": "Java", "proficiency": "expert"}, {"language": "Kotlin", "proficiency": "intermediate"}],
        "past_employers": ["MobiTech", "AppStart"],
        "current_project": {"name": "MobileBank", "description": "A next-gen mobile banking solution."},
        "accolades": ["Best Mobile App Developer 2022", "Tech Innovator Award 2021"],
        "hobbies": ["photography", "cycling"]
    },
    {
        "name": "Bob",
        "role": "Frontend Developer",
        "experience": 3,
        "education": {"degree": "BSc in Software Engineering", "university": "University of Manchester"},
        "expertise": "web development",
        "tech_stack": [{"language": "JavaScript", "proficiency": "expert"}, {"language": "React", "proficiency": "advanced"}],
        "past_employers": ["WebGenius", "SiteMakers"],
        "current_project": {"name": "WebStore", "description": "A comprehensive e-commerce platform."},
        "accolades": ["Web Developer of the Year 2020"],
        "hobbies": ["painting", "chess"]
    }
]

def content_determination(dev):
    return dev

def document_structuring(dev):
    return {
        "introduction": [dev['name'], dev['role'], dev['experience'], dev['education']],
        "skills": [dev['expertise'], dev['tech_stack']],
        "experience": [dev['past_employers'], dev['accolades']],
        "current_work": [dev['current_project']],
        "personal": [dev['hobbies']]
    }

def aggregation(structured_dev):
    aggregated_data = {}
    aggregated_data["introduction"] = f"{structured_dev['introduction'][0]}, a {structured_dev['introduction'][1]} with {structured_dev['introduction'][2]} years of experience, graduated with a {structured_dev['introduction'][3]['degree']} from {structured_dev['introduction'][3]['university']}."
    tech_stack = ', '.join([f"{t['language']} ({t['proficiency']})" for t in structured_dev["skills"][1]])
    aggregated_data["skills"] = f"Specialising in {structured_dev['skills'][0]}, they are proficient in {tech_stack}."
    past_employers = ', '.join(structured_dev['experience'][0])
    accolades = ', '.join(structured_dev['experience'][1])
    aggregated_data["experience"] = f"Having previously worked at {past_employers}, they have been awarded with {accolades}."
    project = structured_dev['current_work'][0]
    aggregated_data["current_work"] = f"Currently, they're involved in the project '{project['name']}', which is described as: {project['description']}."
    hobbies = ', '.join(structured_dev['personal'][0][:-1]) + ' and ' + structured_dev['personal'][0][-1]
    aggregated_data["personal"] = f"Outside of professional life, their interests include {hobbies}."
    return aggregated_data

def lexical_choice(aggregated_dev):
    text = aggregated_dev["skills"].replace("proficient", "skilled")
    aggregated_dev["skills"] = text
    return aggregated_dev

def referring_expression(aggregated_dev):
    intro = aggregated_dev["introduction"].replace(aggregated_dev['name'], f"{aggregated_dev['name']} (hereinafter referred to as the developer)")
    pronoun = 'they'
    possessive_pronoun = 'their'
    skills = aggregated_dev["skills"].replace(aggregated_dev['name'], pronoun)
    experience = aggregated_dev["experience"].replace(aggregated_dev['name'], pronoun)
    current_work = aggregated_dev["current_work"].replace(aggregated_dev['name'], pronoun)
    if pronoun == 'they':
        current_work = current_work.replace('has', 'have')
    if any(employer in aggregated_dev["current_work"] for employer in aggregated_dev["experience"][0]):
        current_work = current_work.replace("Currently", f"Following {possessive_pronoun} tenure at {', '.join(aggregated_dev['experience'][0])}")
    personal = aggregated_dev["personal"]
    if 'coding' in personal:
        personal = personal.replace('coding', 'this activity')
    referred_content = {
        "introduction": intro,
        "skills": skills,
        "experience": experience,
        "current_work": current_work,
        "personal": personal
    }
    return referred_content

def realisation(lexical_dev):
    intro = lexical_dev["introduction"]
    skills = "Delving into technicalities, " + lexical_dev["skills"]
    experience = lexical_dev["experience"].replace(", they have", ". Additionally, they have")
    current_work = "On the present front, " + lexical_dev["current_work"]
    personal = "When away from the code, " + lexical_dev["personal"]
    return f"{intro} {skills} {experience} {current_work} {personal}"

for dev in developers:
    content = content_determination(dev)
    structured = document_structuring(content)
    aggregated = aggregation(structured)
    lexically_enriched = lexical_choice(aggregated)
    referred = referring_expression(lexically_enriched)
    final_output = realisation(referred)
    print(final_output, "\n")
```
