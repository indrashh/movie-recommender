# 1. import
import streamlit as st
import pickle
import pandas as pd
import requests
import os

# 2. config + title
st.set_page_config(page_title="Movie Recommender System")
st.title("🎬 Movie Recommender System")

# 3. load data (pickle)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

movies_dict = pickle.load(open(os.path.join(BASE_DIR, "movies_dict.pkl"), "rb"))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open(os.path.join(BASE_DIR, "similarity.pkl"), "rb"))

# 4. API KEY
API_KEY = "8265bd1679663a7ea12ac168da84d2e8"

# 5. fetch poster
@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
    data = requests.get(url).json()

    if data.get("poster_path") is None:
        return "https://via.placeholder.com/500x750?text=No+Image"

    return "https://image.tmdb.org/t/p/w500" + data["poster_path"]

# 6. 👉 TARUH KODE recommend() DI SINI
@st.cache_data(show_spinner=False)
def recommend(movie_title):
    movie_index = movies[movies["title"] == movie_title].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters

# 7. UI (PALING BAWAH)
selected_movie_name = st.selectbox(
    "Choose your favorite movie:",
    movies["title"].values
)

if st.button("Recommend"):
    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.text(names[i])
            st.image(posters[i], use_container_width=True)
