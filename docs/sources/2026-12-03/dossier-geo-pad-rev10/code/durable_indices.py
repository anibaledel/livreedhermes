# SPDX-License-Identifier: AGPL-3.0-only
"""Persistent mask-index registry. Keep the same database for the key lifetime."""
import sqlite3
from pathlib import Path
from contextlib import closing


class DurableIndices:
    def __init__(self, path, *, create=False):
        suffix = "rwc" if create else "rw"
        self.uri = Path(path).resolve().as_uri() + "?mode=" + suffix
        with closing(self._connect()) as db, db:
            if not create:
                db.execute("SELECT idx FROM used LIMIT 0")
                return
            db.execute("""CREATE TABLE IF NOT EXISTS used (
                key_id TEXT NOT NULL, role TEXT NOT NULL, idx INTEGER NOT NULL,
                PRIMARY KEY (key_id, role, idx))""")

    def _connect(self):
        db = sqlite3.connect(self.uri, uri=True, isolation_level=None)
        db.execute("PRAGMA synchronous = FULL")
        return db

    def reserve(self, key_id, size, count):
        with closing(self._connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            used = {row[0] for row in db.execute(
                "SELECT idx FROM used WHERE key_id=? AND role='send'", (key_id,))}
            indices = [i for i in range(size) if i not in used][:count]
            if len(indices) != count:
                raise RuntimeError("mask pool exhausted; rotate the key")
            db.executemany("INSERT INTO used VALUES (?, 'send', ?)",
                           ((key_id, i) for i in indices))
        return indices

    def consume(self, key_id, indices):
        try:
            with closing(self._connect()) as db, db:
                db.execute("BEGIN IMMEDIATE")
                db.executemany("INSERT INTO used VALUES (?, 'receive', ?)",
                               ((key_id, i) for i in indices))
        except sqlite3.IntegrityError:
            return False
        return True
