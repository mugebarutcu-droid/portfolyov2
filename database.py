import sqlite3

DB = "portfolyo.db"

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def create_db():
    con = connect()
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS portfolyo(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        image TEXT,
        link TEXT)""")
    cur.execute("""
CREATE TABLE IF NOT EXISTS messages(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                messages TEXT NOT NULL,
                date TEXT DEFAULT CURRENT_TIMESTAMP)""")
    cur.execute("SELECT COUNT(*) FROM portfolyo")
    if cur.fetchone()[0] == 0:
        # BURAYI KENDİ PROJELERİNLE DEĞİŞTİR
       pass

    con.commit()
    con.close()

def all_project():
    con = connect()
    cur = con.cursor()
    projects=cur.execute("SELECT*FROM portfolyo").fetchall()
    con.close()
    return projects

def save_message(name,email,message):
    con = connect()
    cur = con.cursor()
    cur.execute("INSERT INTO messages(name,email,message)VALUES (?, ?, ?)",
                (name,email,message) )
    con.commit()
    con.close()

def get_project(id):
    con = connect()
    cur = con.cursor()
    project=cur.execute("SELECT*FROM portfolyo WHERE id =?",
                        (id)).fetchone()
    con.close()
    return project
if __name__=="__main__":
    create_db()
