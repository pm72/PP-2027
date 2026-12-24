class MovieTicket:
  ciname_name = "Rustaveli Cinema"
  total_tickets_sold = 0


  def __init__(self, movie_title, seat_number, price):
    self.movie_title = movie_title
    self.seat_number = seat_number
    self.price = print

    MovieTicket.total_tickets_sold += 1


  def display(self):
    print(f"\n{'=' * 40}\n")
    print(f"{MovieTicket.ciname_name}")
    print(f"Title: {self.movie_title}")
    print(f"Number of Seat: {self.seat_number}")

  
  def get_sold_tickets(self):
    print(f"\n{'=' * 40}\n")
    print(f"Total number of sold tikets: {MovieTicket.total_tickets_sold}")  


# ==================
mt1 = MovieTicket("You Can See Everything", 56, 18.37)
mt2 = MovieTicket("The Mummy 5", 112, 20.15)
mt3 = MovieTicket("The Odyssey", 87, 23.64)


mt1.display()
mt2.display()
mt3.display()

mt1.get_sold_tickets()




'''

1. Create a class named 'MovieTicket'.

2. The class should have class attributes : 'cinema_name = "Rustaveli Cinema" (common for all tickets) and total_tickets_sold = 0' (to track how many tickets have been sold in total).

3. In the constructor (' __ init_'), accept and store individual object attributes: 'movie_title', 'seat_number', and 'price'.

4. Inside the constructor, increment the total sold count using 'MovieTicket.total_tickets_sold +=1' so that every time a new ticket object is created, the count automatically increases.

5. Create 2-3 ticket objects, print their individual details, and finally check the total number of sold tickets.

'''