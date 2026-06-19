movies = {
    "action": ["Avengers", "John Wick", "Mission Impossible"],
    "comedy": ["3 Idiots", "Hera Pheri", "Dhamaal"],
    "horror": ["The Conjuring", "Annabelle", "Insidious"],
    "romance": ["Titanic", "The Notebook", "La La Land"]
}

print("🎬 Movie Recommendation System")

genre = input("Enter genre (action/comedy/horror/romance): ").lower()

if genre in movies:
    print("\nRecommended Movies:")
    for movie in movies[genre]:
        print("-", movie)
else:
    print("Sorry, genre not available.")