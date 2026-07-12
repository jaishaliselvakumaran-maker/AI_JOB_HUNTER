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

            date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        self.connection.commit()

    def insert_job(
            self,
            company,
            title,
            location,
            experience,
            apply_link,
            source):

        self.cursor.execute("""

        INSERT OR IGNORE INTO jobs(

        company,
        title,
        location,
        experience,
        apply_link,
        source

        )

        VALUES(?,?,?,?,?,?)

        """,

        (

        company,
        title,
        location,
        experience,
        apply_link,
        source

        ))

        self.connection.commit()

    def total_jobs(self):

        self.cursor.execute("SELECT COUNT(*) FROM jobs")

        return self.cursor.fetchone()[0]

    def close(self):

        self.connection.close()