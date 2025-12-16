import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer

# Load dataset
movies = pd.read_csv("tmdb_5000_movies.csv")

# Ambil kolom penting
movies = movies[['id', 'title', 'overview']]
movies.dropna(inplace=True)

# Vectorize overview
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(movies['overview']).toarray()

# Hitung similarity
similarity = cosine_similarity(vectors)

# Simpan ke file
pickle.dump(movies.to_dict(), open("movies_dict.pkl", "wb"))
pickle.dump(similarity, open("similarity.pkl", "wb"))

print("✅ movies_dict.pkl dan similarity.pkl berhasil dibuat")
