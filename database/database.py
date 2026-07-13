import sqlite3
import config


class Database:

    def __init__(self):

        self.connection = sqlite3.connect(config.DATABASE_FILE)

        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            company TEXT,

            title TEXT,

            location TEXT,

            experience TEXT,

            apply_link TEXT UNIQUE,

            source TEXT,

            score INTEGER DEFAULT 0,

            status TEXT DEFAULT 'New',

            date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        self.connection.commit()

        self.upgrade_database()

    def upgrade_database(self):

        self.cursor.execute("PRAGMA table_info(jobs)")

        columns = [
            column[1]
            for column in self.cursor.fetchall()
        ]

        if "score" not in columns:

            self.cursor.execute(
                "ALTER TABLE jobs ADD COLUMN score INTEGER DEFAULT 0"
            )

        if "status" not in columns:

            self.cursor.execute(
                "ALTER TABLE jobs ADD COLUMN status TEXT DEFAULT 'New'"
            )

        self.connection.commit()

    def job_exists(
        self,
        company,
        title,
        location
    ):

        self.cursor.execute("""

        SELECT id

        FROM jobs

        WHERE

        company=?
        AND title=?
        AND location=?

        """,

        (

            company,
            title,
            location

        ))

        return self.cursor.fetchone() is not None

    def insert_job(

        self,

        company,

        title,

        location,

        experience,

        apply_link,

        source,

        score=0

    ):

        if self.job_exists(

            company,

            title,

            location

        ):

            return False

        self.cursor.execute("""

        INSERT OR IGNORE INTO jobs(

            company,

            title,

            location,

            experience,

            apply_link,

            source,

            score

        )

        VALUES(?,?,?,?,?,?,?)

        """,

        (

            company,

            title,

            location,

            experience,

            apply_link,

            source,

            score

        ))

        self.connection.commit()

        return True

    def total_jobs(self):

        self.cursor.execute(

            "SELECT COUNT(*) FROM jobs"

        )

        return self.cursor.fetchone()[0]

    def get_all_jobs(self):

        self.cursor.execute("""

        SELECT

        company,
        title,
        location,
        experience,
        source,
        score,
        status

        FROM jobs

        ORDER BY score DESC

        """)

        return self.cursor.fetchall()

    def close(self):

        self.connection.close()