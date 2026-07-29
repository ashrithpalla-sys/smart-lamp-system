import sqlite3
from datetime import datetime



class MemoryDatabase:


    def __init__(
        self,
        path="memories.db"
    ):

        self.conn = sqlite3.connect(
            path,
            check_same_thread=False
        )


        self.create_tables()



    def create_tables(self):


        self.conn.execute(
        """

        CREATE TABLE IF NOT EXISTS objects(

            id INTEGER PRIMARY KEY,

            label TEXT,

            confidence REAL,

            location TEXT,

            first_seen TEXT,

            last_seen TEXT,

            times_seen INTEGER

        )

        """
        )


        self.conn.execute(
        """

        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY,

            name TEXT UNIQUE,

            first_seen TEXT,

            interactions INTEGER

        )

        """
        )


        self.conn.execute(
        """

        CREATE TABLE IF NOT EXISTS behavior(

            id INTEGER PRIMARY KEY,

            action TEXT,

            result TEXT,

            timestamp TEXT

        )

        """
        )


        self.conn.commit()

    def add_object(
        self,
        label,
        confidence,
        location
    ):


        now = datetime.now().isoformat()


        self.conn.execute(

        """

        INSERT INTO objects

        (
        label,
        confidence,
        location,
        first_seen,
        last_seen,
        times_seen
        )

        VALUES (?,?,?,?,?,?)

        """,

        (
            label,
            confidence,
            location,
            now,
            now,
            1
        )

        )


        self.conn.commit()
        
    def update_object(
        self,
        label,
        location
    ):


        now=datetime.now().isoformat()



        self.conn.execute(

        """

        UPDATE objects

        SET

        last_seen=?,

        location=?,

        times_seen=times_seen+1


        WHERE label=?

        """,

        (
            now,
            location,
            label
        )

        )


        self.conn.commit()