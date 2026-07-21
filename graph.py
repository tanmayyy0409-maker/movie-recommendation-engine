import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
movies = pd.read_csv("movies.csv")

# Count movies in each genre
genre_count = movies["genre"].value_counts()

# Create the graph
plt.figure(figsize=(8,5))
plt.bar(genre_count.index, genre_count.values)

plt.title("Number of Movies by Genre")
plt.xlabel("Genre")
plt.ylabel("Number of Movies")

# Save the graph
plt.savefig("movie_chart.png")

# Display the graph
plt.show()

print("Chart Created Successfully!")