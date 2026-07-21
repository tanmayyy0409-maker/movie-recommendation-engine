import pandas as pd

# Load the dataset

movies = pd.read_csv("movies.csv")

print("=" * 50)
print("        MOVIE RECOMMENDATION ENGINE")
print("=" * 50)

# Display available genres

print("\nAvailable Genres:")
genres = movies["genre"].unique()

for genre in genres:
    print("-", genre)

# Take input from the user

user_genre = input("\nEnter your favorite genre: ")

# Find matching movies

recommended_movies = movies[movies["genre"].str.lower() == user_genre.lower()]

print("\nRecommended Movies:\n")

if recommended_movies.empty:
   print("Sorry! No movies found for this genre.")
else:
 for index, row in recommended_movies.iterrows():
    print(row["title"])

print("\nThank you for using the Movie Recommendation Engine!")
