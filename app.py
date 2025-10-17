import streamlit as st
import pickle
from myfunction_67130701919 import get_movie_recommendations

# Streamlit app title
st.title("🎬 Movie Recommendation System")

# Load data
with open('recommendation_data.pkl', 'rb') as file:
    user_similarity_df, user_movie_ratings = pickle.load(file)

# Sidebar: select user ID
user_id = st.number_input("Enter User ID:", min_value=1, step=1, value=5)

# Sidebar: number of recommendations
num_recs = st.slider("Number of recommendations:", 1, 20, 10)

# Button to get recommendations
if st.button("Get Recommendations"):
    recommendations = get_movie_recommendations(user_id, user_similarity_df, user_movie_ratings, num_recs)
    
    st.subheader(f"Top {num_recs} movie recommendations for User {user_id}:")
    for i, movie_title in enumerate(recommendations, start=1):
        st.write(f"{i}. 🎥 {movie_title}")

# Optional: footer
st.markdown("---")
st.caption("Developed with ❤️ using Streamlit")

