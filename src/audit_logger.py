"""SQLite audit persistence; one short-lived connection per operation."""
import json
import os
import sqlite3

DB_PATH = os.getenv("VOICEGUARD_DB", "voiceguard.db")

def initialize_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS audits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT NOT NULL,
                status TEXT NOT NULL,
                risk_level TEXT NOT NULL,
                violation_count INTEGER NOT NULL,
                result_json TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_audit(result: dict):
    initialize_db()
    with sqlite3.connect(DB_PATH, timeout=10) as conn:
        conn.execute(
            """INSERT INTO audits
               (conversation_id, status, risk_level, violation_count, result_json)
               VALUES (?, ?, ?, ?, ?)""",
            (result["conversation_id"], result["status"], result["risk_level"],
             result["violation_count"], json.dumps(result)),
        )

def list_audits(limit: int = 100):
    initialize_db()
    with sqlite3.connect(DB_PATH, timeout=10) as conn:
        rows = conn.execute(
            """SELECT id, conversation_id, status, risk_level,
                      violation_count, created_at
               FROM audits ORDER BY id DESC LIMIT ?""",
            (limit,),
        ).fetchall()
    keys = ["id", "conversation_id", "status", "risk_level",
            "violation_count", "created_at"]
    return [dict(zip(keys, row)) for row in rows]
