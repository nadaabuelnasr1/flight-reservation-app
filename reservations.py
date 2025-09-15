import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from database import get_all_reservations, delete_reservation

class ReservationsPage(tk.Frame):
    def __init__(self, parent, show_page):
        super().__init__(parent)
        self.show_page = show_page

        tk.Label(self, text="Reservations List", font=("Arial", 14)).pack(pady=10)

        self.tree = ttk.Treeview(self, columns=("ID", "Name", "Flight Num", "Departure", "Destination", "Date", "Seat"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Flight Num", text="Flight Num")
        self.tree.heading("Departure", text="Departure")
        self.tree.heading("Destination", text="Destination")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Seat", text="Seat")
        self.tree.pack(fill="both", expand=True)

        button_frame = tk.Frame(self)
        button_frame.pack(pady=10)

        edit_button = tk.Button(button_frame, text="Edit", command=self.edit_selected)
        edit_button.pack(side="left", padx=5)

        delete_button = tk.Button(button_frame, text="Delete", command=self.delete_selected)
        delete_button.pack(side="left", padx=5)

        back_button = tk.Button(button_frame, text="Back", command=lambda: self.show_page('HomePage'))
        back_button.pack(side="left", padx=5)

        self.load_data()

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        reservations = get_all_reservations()
        for res in reservations:
            self.tree.insert("", "end", values=res)

    def get_selected_id(self):
        selected = self.tree.selection()
        if selected:
            return self.tree.item(selected[0])['values'][0]
        messagebox.showerror("Error", "No reservation selected!")
        return None

    def edit_selected(self):
        res_id = self.get_selected_id()
        if res_id:
            self.show_page('EditReservationPage', res_id)

    def delete_selected(self):
        res_id = self.get_selected_id()
        if res_id:
            if messagebox.askyesno("Confirm", "Delete this reservation?"):
                delete_reservation(res_id)
                self.load_data()