import streamlit as st
from recommendation import recommend_movies


# Page configuration
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)


# Title
st.title("🎬 Movie Recommendation System")

st.write(
    "Enter a movie you like and get similar movie recommendations."
)


# Movie input
movie_name = st.text_input(
    "Enter Movie Name",
    placeholder="Example: Iron Man"
)


# Number of recommendations
number = st.slider(
    "Number of Recommendations",
    min_value=1,
    max_value=10,
    value=5
)


# Recommendation button
if st.button("🔍 Recommend Movies"):

    if movie_name.strip() == "":

        st.warning(
            "Please enter a movie name."
        )

    else:

        recommendations = recommend_movies(
            movie_name,
            number
        )

        if recommendations is None:

            st.error(
                "Movie not found in our database."
            )

            st.info(
                "Try movies such as Iron Man, "
                "Avatar, Titanic, Batman Begins, "
                "Interstellar or Harry Potter."
            )

        else:

            st.success(
                f"Recommendations for {movie_name}"
            )

            for movie in recommendations:

                st.subheader(
                    f"🎥 {movie['title']}"
                )

                st.write(
                    f"**Genre:** {movie['genre']}"
                )

                st.write(
                    f"**Similarity:** "
                    f"{movie['similarity']}%"
                )

                st.divider()


# Footer
st.caption(
    "Movie Recommendation System | "
    "Python + Machine Learning"
)