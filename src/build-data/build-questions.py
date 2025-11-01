from joblib import dump
from src.processing.preprocess import to_tokens
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
import pandas as pd

df = pd.read_csv("data/COMP3074-CW1-Dataset.csv")
topics = (0.3, list(df["Document"]))
questions = (0.5, list(df["Question"]))
answers = (0.2, list(df["Answer"]))


def analyser(doc):
    return list(
        map(
            lambda x: x[0],
            filter(
                lambda x: x[1] != ".",
                to_tokens(doc),
            ),
        )
    )


vectoriser = CountVectorizer(analyzer=analyser)
vectoriser.fit(topics[1] + questions[1] + answers[1])
transformer = TfidfTransformer(use_idf=True, sublinear_tf=True)

all_counts = None


for weight, entries in [topics, questions, answers]:
    counts = vectoriser.transform(entries)
    if all_counts is None:
        all_counts = counts
    else:
        all_counts += counts

transformer = transformer.fit(all_counts)

m = None

for weight, entries in [topics, questions, answers]:
    X_train_tf = transformer.transform(all_counts)
    if m is None:
        m = X_train_tf * weight
    else:
        m += X_train_tf * weight


dump(m, "data/questions_matrix.joblib")
dump(vectoriser.get_feature_names_out(), "data/questions_features.joblib")
dump(transformer, "data/questions_transformer.joblib")
dump(answers[1], "data/answers.joblib")
