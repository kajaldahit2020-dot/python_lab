# Find movies released in 2025 that user has not watched
movies_2025 = set(input("Enter movies released in year 2025: ").split(","))
watched_movies = set(input("Enter movies watched: ").split(","))
not_watched_movies = movies_2025 - watched_movies
print(f"movie released in year 2025 you have not watched:{not_watched_movies}")
