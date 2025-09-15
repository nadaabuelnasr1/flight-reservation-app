import tkinter as tk
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditReservationPage
from database import create_table

create_table()  
root = tk.Tk()
root.title("Flight Reservation App")
root.geometry("600x400")

container = tk.Frame(root)
container.pack(fill="both", expand=True)
container.grid_rowconfigure(0, weight=1)
container.grid_columnconfigure(0, weight=1)

pages = {}

def show_page(page_name, *args):
    for page in pages.values():
        page.grid_forget()
    page = pages[page_name]
    page.grid(row=0, column=0, sticky="nsew")
    if hasattr(page, 'load_data'):
        page.load_data(*args)

pages['HomePage'] = HomePage(container, show_page)
pages['BookingPage'] = BookingPage(container, show_page)
pages['ReservationsPage'] = ReservationsPage(container, show_page)
pages['EditReservationPage'] = EditReservationPage(container, show_page)

show_page('HomePage')

root.mainloop()