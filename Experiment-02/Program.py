# Experiment No: 02
# Title: Design a Python program using the SMS Spam Collection dataset to preprocess text messages, perform feature extraction using Bag-of-Words and TF-IDF techniques, and conduct basic natural language analysis to identify frequently occurring terms and message patterns.

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

df = pd.read_csv("spam.csv")
df["message"] = df["message"].str.lower().str.replace(r"[^a-z\s]", "", regex=True)

print("Message counts:\n", df["label"].value_counts())

bow = CountVectorizer(stop_words="english")
B = bow.fit_transform(df["message"])

tfidf = TfidfVectorizer(stop_words="english")
T = tfidf.fit_transform(df["message"])

terms = pd.Series(B.sum(axis=0).A1, index=bow.get_feature_names_out())
print("Top 10 terms:\n", terms.nlargest(10))
