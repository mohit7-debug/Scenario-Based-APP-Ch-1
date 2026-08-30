# Movie Collection Management System

class Movie:
    def __init__(self, name, rating, ticket_price):
        self.name = name
        self.rating = rating
        self.ticket_price = ticket_price

        # Categorize movie based on rating
        if rating >= 8:
            self.category = "Hit"
        elif rating >= 5:
            self.category = "Average"
        else:
            self.category = "Flop"


class Cinema:
    def __init__(self):
        self.movies = []

    # Add movie
    def add_movie(self, movie):
        self.movies.append(movie)

    # Display movie details
    def display_movies(self):
        print("\n----- Movie Details -----")

        for movie in self.movies:
            print("Movie Name  :", movie.name)
            print("Rating      :", movie.rating)
            print("Ticket Price: ₹", movie.ticket_price)
            print("Category    :", movie.category)
            print("-------------------------")


# Create Cinema object
cinema = Cinema()

# Create Movie objects
movie1 = Movie("Avengers", 8.5, 250)
movie2 = Movie("Dangal", 7.5, 200)
movie3 = Movie("Example Movie", 4.0, 150)

# Add movies to cinema
cinema.add_movie(movie1)
cinema.add_movie(movie2)
cinema.add_movie(movie3)

# Display movie details
cinema.display_movies()