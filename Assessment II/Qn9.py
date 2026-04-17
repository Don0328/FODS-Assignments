# PROGRAM: Movie Details Storage
# Stores details of 3 movies in a dictionary and displays them
# Create an empty list to hold all 3 movie dictionaries
movies = []
# Loop 3 times to collect info for 3 movies
for i in range(1, 4):
    print(f"\n--- Enter details for Movie {i} ---")

    # Collect each piece of information
    title    = input("Title:        ")
    director = input("Director:     ")
    year     = input("Release Year: ")
    rating   = input("Rating (1-10): ")

    # Create a dictionary for this movie with all its details
    movie = {
        "Title":    title,
        "Director": director,
        "Year":     year,
        "Rating":   rating
    }

    # Add this movie's dictionary to our list
    movies.append(movie)
# Now display all movies
print("\n" + "="*40)
print("       MOVIE COLLECTION")
print("="*40)
# Loop through each movie in the list
for i, movie in enumerate(movies, start=1):
    print(f"\nMovie {i}:")
    # .items() gives us each key-value pair
    for key, value in movie.items():
        print(f"  {key}: {value}")