import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
SQL_DIR = PROJECT_ROOT / "sql"

DEFAULT_DB_PATH = DATA_DIR / "library.db"
SCHEMA_PATH = SQL_DIR / "schema.sql"
SEED_PATH = SQL_DIR / "seed.sql"


def get_connection(db_path: Path = DEFAULT_DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    schema = SCHEMA_PATH.read_text(encoding="utf-8")
    conn.executescript(schema)
    conn.commit()


def seed_db(conn: sqlite3.Connection) -> None:
    seed = SEED_PATH.read_text(encoding="utf-8")
    conn.executescript(seed)
    conn.commit()


def setup_database(db_path: Path = DEFAULT_DB_PATH, with_seed: bool = False) -> sqlite3.Connection:
    conn = get_connection(db_path)
    init_db(conn)

    if with_seed:
        count = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
        if count == 0:
            seed_db(conn)

    return conn
