from recommendation import recommend_movies


movie = input(
    "Enter a movie name: "
)


recommendations = recommend_movies(
    movie,
    5
)


if recommendations is None:

    print("\nMovie not found.")

else:

    print("\nRecommended Movies:")
    print("-" * 40)

    for movie in recommendations:

        print(
            f"{movie['title']} "
            f"({movie['genre']})"
        )

        print(
            f"Similarity: "
            f"{movie['similarity']}%"
        )

        print("-" * 40)