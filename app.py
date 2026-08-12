import numpy as np
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

st.title("Movie Recommender")
st.write("pick a movie, get similar ones based on the plot")


@st.cache_data
def load_data():
    return pd.read_csv("movies.csv")


@st.cache_resource
def build_similarity(df):
    tfidf = TfidfVectorizer(stop_words="english")
    tfidf_matrix = tfidf.fit_transform(df["overview"])
    return linear_kernel(tfidf_matrix, tfidf_matrix)


df = load_data()
similarity_matrix = build_similarity(df)
indices = pd.Series(df.index, index=df["title"])


def recommend(title, top_n=3):
    idx = indices[title]
    scores = list(enumerate(similarity_matrix[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    scores = scores[1:top_n + 1]
    movie_indices = [i[0] for i in scores]
    return df["title"].iloc[np.array(movie_indices)].tolist()


movie_choice = st.selectbox("choose a movie", sorted(df["title"].unique()))

if st.button("get recommendations"):
    results = recommend(movie_choice)
    st.write("movies similar to", movie_choice)
    for movie in results:
        st.write("-", movie)
