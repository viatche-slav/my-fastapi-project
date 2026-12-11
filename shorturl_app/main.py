import sqlite3
from contextlib import closing
from pathlib import Path
from secrets import token_urlsafe

from fastapi import Body, FastAPI, Request
from fastapi.responses import RedirectResponse

app = FastAPI()
DB = Path(__file__).with_name("data") / "shorturl.sqlite3"
DB.parent.mkdir(exist_ok=True)


def query(sql, params=()):
    with closing(sqlite3.connect(DB)) as db, db:
        db.row_factory = sqlite3.Row
        return db.execute(sql, params).fetchall()


query("""CREATE TABLE IF NOT EXISTS links (
    short_id TEXT PRIMARY KEY,
    full_url TEXT NOT NULL
)""")


@app.post("/shorten")
def shorten(request: Request, url=Body(embed=True)):
    while True:
        short_id = token_urlsafe(6)
        rows = query(
            """
                INSERT INTO links (short_id, full_url)
                VALUES (?, ?)
                ON CONFLICT(short_id) DO NOTHING
                RETURNING short_id
            """,
            (short_id, url)
        )
        if rows:
            return {"short_url": str(request.url_for("redirect", short_id=short_id))}


@app.get("/stats/{short_id}")
def stats(short_id):
    rows = query("SELECT full_url FROM links WHERE short_id=?", (short_id,))
    if rows:
        return dict(rows[0])


@app.get("/{short_id}")
def redirect(short_id):
    link = stats(short_id)
    if link:
        return RedirectResponse(link["full_url"])
