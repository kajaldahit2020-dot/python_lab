'''Ask user for movies released in year 2025 and store as set. Ask user again for movies watched (any year) and perform following
Find movies released in 2025 that user has watched'''
movies_2025 = set(input("Enter movies released in 2025: ").split(" , "))
watched_movies = set(input("Enter movies watched: ").split(" , "))
common_movie = movies_2025 & watched_movies
print(f"movies released in 2025 that user has watched: {common_movie}")
# Hint : first split and then convert to set