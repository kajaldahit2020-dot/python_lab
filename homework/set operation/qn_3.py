# Find movies watched by user that were not released in 2025
movies_2025 = set(input("Enter movies released in 2025: ").split(","))
watched_movies = set(input("Enter movies watched: ").split(","))
not_release_2025 = watched_movies - movies_2025
print(f"Movies watched by user that were not released in 2025: {not_release_2025}")
