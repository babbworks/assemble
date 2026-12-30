"""Saved records: what has already been read and verified, kept in SQLite.

Only records are saved; state is folded from them on every read, so a saved
view can never disagree with the rules. A view is deletable at any time. It
is never an authority: every read still asks the Writer, which decides who
may see the board.
"""
import hashlib
import json
import os
import pathlib
import sqlite3


class RecordStore:
    def __init__(self, directory):
        self.dir = pathlib.Path(directory)
        self.dir.mkdir(parents=True, exist_ok=True, mode=0o700)

    def _path(self, board):
        # hashed: board names may differ only by case
        return self.dir / (hashlib.sha256(board.encode()).hexdigest() + ".db")

    def _open(self, board):
        path = self._path(board)
        os.close(os.open(path, os.O_CREAT | os.O_WRONLY, 0o600))
        db = sqlite3.connect(path)
        db.execute("create table if not exists records "
                   "(sequence integer primary key, line text, record text)")
        return db

    def load(self, board):
        """(records, last journal line); ([], None) when nothing usable."""
        try:
            db = self._open(board)
            try:
                rows = db.execute("select line, record from records "
                                  "order by sequence").fetchall()
            finally:
                db.close()
            records = [json.loads(r[1]) for r in rows]
            if [r["position"] for r in records] != \
                    list(range(1, len(records) + 1)):
                raise ValueError("saved positions are not a run")
        except (sqlite3.Error, ValueError, KeyError, TypeError):
            self.drop(board)
            return [], None
        return records, rows[-1][0] if rows else None

    def append(self, board, start, lines, records):
        db = self._open(board)
        try:
            with db:
                db.executemany(
                    "insert or replace into records values (?, ?, ?)",
                    [(start + i, line, json.dumps(record))
                     for i, (line, record) in enumerate(zip(lines, records))])
        finally:
            db.close()

    def drop(self, board):
        self._path(board).unlink(missing_ok=True)


def store_from_env():
    directory = os.environ.get("ASSEMBLE_VIEW_DIR")
    return RecordStore(directory) if directory else None
