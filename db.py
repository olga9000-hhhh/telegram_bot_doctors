import sqlite3

# Connect to the SQLite database (creates ratings.db file if it doesn't exist)
conn = sqlite3.connect('ratings.db', check_same_thread=False)
cursor = conn.cursor()

# Create a table to store ratings if it doesn't already exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS ratings (
    doctor_name TEXT,
    rating INTEGER
)
''')
conn.commit()

# Function to insert a rating into the database
def insert_rating(doctor_name, rating):
    cursor.execute('INSERT INTO ratings (doctor_name, rating) VALUES (?, ?)', (doctor_name, rating))
    conn.commit()

# Function to get the average rating of a doctor
def get_average_rating(doctor_name):
    cursor.execute('SELECT rating FROM ratings WHERE doctor_name = ?', (doctor_name,))
    ratings = [row[0] for row in cursor.fetchall()]
    if ratings:
        return sum(ratings) / len(ratings)
    return None
