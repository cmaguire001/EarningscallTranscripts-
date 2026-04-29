from __future__ import annotations

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation


def extract_topics(documents: list[str], n_topics: int = 4) -> list[list[str]]:
    vec = CountVectorizer(stop_words="english", max_features=2000)
    x = vec.fit_transform(documents)
    lda = LatentDirichletAllocation(n_components=n_topics, random_state=42)
    lda.fit(x)
    vocab = vec.get_feature_names_out()
    topics = []
    for topic in lda.components_:
        top_terms = [vocab[i] for i in topic.argsort()[-8:][::-1]]
        topics.append(top_terms)
    return topics
