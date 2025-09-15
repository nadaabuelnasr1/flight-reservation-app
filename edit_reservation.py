import tkinter as tk
from tkinter import messagebox
from database import get_all_reservations, update_reservation

class EditReservationPage(tk.Frame):
    def __init__(self, parent, show_page):
        super().__init__(parent)
        self.show_page = show_page
        self.res_id = None

        tk.Label(self, text="Edit Reservation", font=("Arial", 14)).pack(pady=10)

        self.name_entry = self.create_entry("Passenger Name")
        self.flight_num_entry = self.create_entry("Flight Number")
        self.departure_entry = self.create_entry("Departure")
        self.destination_entry = self.create_entry("Destination")
        self.date_entry = self.create_entry("Date (YYYY-MM-DD)")
        self.seat_entry = self.create_entry("Seat Number")

        update_button = tk.Button(self, text="Update", command=self.update_reservation)
        update_button.pack(pady=20)

        back_button = tk.Button(self, text="Back", command=lambda: self.show_page('ReservationsPage'))
        back_button.pack()

    def create_entry(self, label_text):
        tk.Label(self, text=label_text).pack()
        entry = tk.Entry(self, width=30)
        entry.pack()
        return entry

    def load_data(self, res_id):
        self.res_id = res_id
        reservations = get_all_reservations()
        for res in reservations:
            if res[0] == res_id:
                self.name_entry.insert(0, res[1])
                self.flight_num_entry.insert(0, res[2])
                self.departure_entry.insert(0, res[3])
                self.destination_entry.insert(0, res[4])
                self.date_entry.insert(0, res[5])
                self.seat_entry.insert(0, res[6])
                break

    def update_reservation(self):
        if not self.res_id:
            return

        name = self.name_entry.get()
        flight_num = self.flight_num_entry.get()
        departure = self.departure_entry.get()
        destination = self.destination_entry.get()
        date = self.date_entry.get()
        seat = self.seat_entry.get()

        if not all([name, flight_num, departure, destination, date, seat]):
            messagebox.showerror("Error", "All fields are required!")
            return

        update_reservation(self.res_id, name, flight_num, departure, destination, date, seat)
        messagebox.showinfo("Success", "Reservation updated!")
        self.show_page('ReservationsPage')