import sqlite3

def create_connection():
    try:
        conn = sqlite3.connect('flights.db')
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def create_table():
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                flight_number TEXT NOT NULL,
                departure TEXT NOT NULL,
                destination TEXT NOT NULL,
                date TEXT NOT NULL,
                seat_number TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()

def add_reservation(name, flight_number, departure, destination, date, seat_number):
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, flight_number, departure, destination, date, seat_number))
        conn.commit()
        conn.close()

def get_all_reservations():
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM reservations')
        rows = cursor.fetchall()
        conn.close()
        return rows
    return []

def update_reservation(res_id, name, flight_number, departure, destination, date, seat_number):
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE reservations SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
            WHERE id=?
        ''', (name, flight_number, departure, destination, date, seat_number, res_id))
        conn.commit()
        conn.close()

def delete_reservation(res_id):
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM reservations WHERE id=?', (res_id,))
        conn.commit()
        conn.close()


create_table()