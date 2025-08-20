import streamlit as st
import pickle
import pandas as pd

# Load data
movies = pickle.load(open('netflix.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title("🎬 Netflix Movie & TV Show Recommender")

# User input box
user_input = st.text_input("Enter a movie/show name:")

def recommend(movie):
    try:
        # Find the index of the entered movie
        index = movies[movies['title'].str.lower() == movie.lower()].index[0]
        distances = similarity[index]
        movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

        recommended_movies = []
        for i in movie_list:
            recommended_movies.append(movies.iloc[i[0]].title)
        return recommended_movies
    except:
        return ["Movie/Show not found in dataset. Please try another."]


if st.button("Recommend"):
    recommendations = recommend(user_input)
    if recommendations:
        df = pd.DataFrame(recommendations, columns=["Recommended Movies/TV Shows"])
        st.table(df)  # row-wise table
    else:
        st.warning("Movie/Show not found in dataset. Try another one.")