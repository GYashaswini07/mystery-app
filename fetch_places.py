import sqlite3
import os

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

db = sqlite3.connect(DB_PATH)
cur = db.cursor()

# STATES
states = ["Andhra Pradesh", "Telangana", "Rajasthan", "West Bengal"]

for s in states:
    cur.execute("INSERT OR IGNORE INTO states (name) VALUES (?)", (s,))

# PLACES DATA
places = [
    ("Andhra Pradesh", "Kondaveedu Fort", "Haunted",
     "An ancient fort where shadows whisper at night.",
     "https://source.unsplash.com/600x400/?haunted,fort"),

    ("Telangana", "Golconda Fort", "Mysterious",
     "Echoes of the past still roam these walls.",
     "https://source.unsplash.com/600x400/?ancient,fort"),

    ("Rajasthan", "Bhangarh Fort", "Cursed",
     "India's most haunted place after sunset.",
     "https://source.unsplash.com/600x400/?abandoned,fort"),

    ("West Bengal", "Dow Hill", "Haunted",
     "Footsteps follow you even when no one is there.",
     "https://source.unsplash.com/600x400/?forest,ghost")
]

for p in places:
    cur.execute("""
        INSERT INTO places (state,name,zone,description,image)
        VALUES (?,?,?,?,?)
    """, p)

db.commit()
db.close()

print("👻 Places fetched automatically")
