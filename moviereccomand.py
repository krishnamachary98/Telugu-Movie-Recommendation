import pandas as pd

# Load dataset
df = pd.read_csv("dataset.csv")

def user_input():
    movie = input("Enter movie name: ")
    movie_predict(movie)

def movie_predict(movie):
    # Check if movie exists
    if movie not in df['movie'].values:
        print("Movie not found in dataset")
        return

    # Get details of input movie
    movie_row = df[df['movie'] == movie].iloc[0]

    director = movie_row['director']
    actor = movie_row['actor']
    genre = movie_row['genre']

    print("\nInput Movie Details:")
    print("Director:", director)
    print("Actor:", actor)
    print("Genre:", genre)

    print("\nRecommended Movies:")

    # Recommendation logic (MODEL-BASED AGENT)
    for i in range(len(df)):
        if df['movie'][i] != movie:
            score = 0
            match_count = 0

            if df['director'][i] == director:
                score += 3
                match_count += 1
            if df['genre'][i] == genre:
                score += 2
                match_count += 1
            if df['actor'][i] == actor:
                score += 1
                match_count += 1
                

        if score >= 4 and match_count >= 2:
            print("-", df['movie'][i], "(Best Match)")
        elif score >= 3:
            print("-", df['movie'][i], "(Relevant Match)")


user_input()
