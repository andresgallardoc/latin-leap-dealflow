import sqlite3
import hashlib
from datetime import datetime

DB_PATH = "db/seen.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS startups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url_hash TEXT UNIQUE,
            nombre TEXT,
            descripcion TEXT,
            pais TEXT,
            industria TEXT,
            url TEXT,
            fuente TEXT,
            score INTEGER,
            memo TEXT,
            fecha_ingesta TEXT
        )
    """)
    conn.commit()
    conn.close()

def ya_existe(url):
    h = hashlib.md5(url.encode()).hexdigest()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT 1 FROM startups WHERE url_hash = ?", (h,))
    existe = c.fetchone() is not None
    conn.close()
    return existe

def guardar(startup):
    h = hashlib.md5(startup["url"].encode()).hexdigest()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute("""
            INSERT INTO startups
            (url_hash, nombre, descripcion, pais, industria, url, fuente, score, memo, fecha_ingesta)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (h, startup.get("nombre",""), startup.get("descripcion",""), startup.get("pais",""), startup.get("industria",""), startup.get("url",""), startup.get("fuente",""), startup.get("score",0), startup.get("memo",""), __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M")))
        conn.commit()
    except sqlite3.IntegrityError:
        pass
    conn.close()
