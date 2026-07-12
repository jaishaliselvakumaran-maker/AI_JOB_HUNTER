import sqlite3
import config


class ApplicationTracker:

    def __init__(self):

        self.conn = sqlite3.connect(config.DATABASE_FILE)

        self.cursor = self.conn.cursor()

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS applications(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            company TEXT,

            role TEXT,

            status TEXT,

            applied_date TEXT,

            followup_date TEXT,

            notes TEXT

        )

        """)

        self.conn.commit()


    def add_application(

        self,

        company,

        role,

        applied_date,

        followup_date,

        notes=""

    ):

        self.cursor.execute(

            """

            INSERT INTO applications(

            company,

            role,

            status,

            applied_date,

            followup_date,

            notes

            )

            VALUES(?,?,?,?,?,?)

            """,

            (

                company,

                role,

                "Applied",

                applied_date,

                followup_date,

                notes

            )

        )

        self.conn.commit()


    def update_status(

        self,

        company,

        role,

        status

    ):

        self.cursor.execute(

            """

            UPDATE applications

            SET status=?

            WHERE company=?

            AND role=?

            """,

            (

                status,

                company,

                role

            )

        )

        self.conn.commit()


    def get_all(self):

        self.cursor.execute(

            """

            SELECT * FROM applications

            """

        )

        return self.cursor.fetchall()


    def close(self):

        self.conn.close()