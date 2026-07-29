from datetime import datetime



class UserManager:


    def __init__(
        self,
        database
    ):

        self.db=database



    def register(
        self,
        name
    ):


        self.db.conn.execute(

        """

        INSERT OR IGNORE INTO users

        VALUES(NULL,?,?,?)

        """,

        (

            name,

            datetime.now().isoformat(),

            0

        )

        )


        self.db.conn.commit()



    def interaction(
        self,
        name
    ):


        self.db.conn.execute(

        """

        UPDATE users

        SET interactions =
        interactions + 1

        WHERE name=?

        """,

        (name,)

        )


        self.db.conn.commit()