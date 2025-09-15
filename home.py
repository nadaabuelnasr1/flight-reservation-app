import tkinter as tk

class HomePage(tk.Frame):
    def __init__(self, parent, show_page):
        super().__init__(parent)
        self.show_page = show_page

        label = tk.Label(self, text="Welcome to Flight Reservation System", font=("Arial", 16))
        label.pack(pady=20)

        book_button = tk.Button(self, text="Book Flight", command=lambda: self.show_page('BookingPage'), width=20)
        book_button.pack(pady=10)

        view_button = tk.Button(self, text="View Reservations", command=lambda: self.show_page('ReservationsPage'), width=20)
        view_button.pack(pady=10)