import tkinter as tk
from tkinter import messagebox
from database import add_reservation

class BookingPage(tk.Frame):
    def __init__(self, parent, show_page):
        super().__init__(parent)
        self.show_page = show_page

        tk.Label(self, text="Book a Flight", font=("Arial", 14)).pack(pady=10)

        self.name_entry = self.create_entry("Passenger Name")
        self.flight_num_entry = self.create_entry("Flight Number")
        self.departure_entry = self.create_entry("Departure")
        self.destination_entry = self.create_entry("Destination")
        self.date_entry = self.create_entry("Date (YYYY-MM-DD)")
        self.seat_entry = self.create_entry("Seat Number")

        submit_button = tk.Button(self, text="Submit", command=self.submit_reservation)
        submit_button.pack(pady=20)

        back_button = tk.Button(self, text="Back", command=lambda: self.show_page('HomePage'))
        back_button.pack()

    def create_entry(self, label_text):
        tk.Label(self, text=label_text).pack()
        entry = tk.Entry(self, width=30)
        entry.pack()
        return entry

    def submit_reservation(self):
        name = self.name_entry.get()
        flight_num = self.flight_num_entry.get()
        departure = self.departure_entry.get()
        destination = self.destination_entry.get()
        date = self.date_entry.get()
        seat = self.seat_entry.get()

        if not all([name, flight_num, departure, destination, date, seat]):
            messagebox.showerror("Error", "All fields are required!")
            return

        add_reservation(name, flight_num, departure, destination, date, seat)
        messagebox.showinfo("Success", "Reservation booked!")
        self.show_page('HomePage')