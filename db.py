import sqlite3

def init_db():
    conn = sqlite3.connect("app.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS songs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        path TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        song_id INTEGER,
        note TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_song(name, path):
    conn = sqlite3.connect("app.db")
    c = conn.cursor()

    c.execute("INSERT INTO songs (name, path) VALUES (?, ?)", (name, path))
    song_id = c.lastrowid

    conn.commit()
    conn.close()

    return song_id


def save_notes(song_id, notes):
    conn = sqlite3.connect("app.db")
    c = conn.cursor()

    for n in notes:
        c.execute("INSERT INTO notes (song_id, note) VALUES (?, ?)", (song_id, n))

    conn.commit()
    conn.close()