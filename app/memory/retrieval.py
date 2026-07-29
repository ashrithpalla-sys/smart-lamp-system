class MemoryRetriever:


    def __init__(
        self,
        database
    ):

        self.db=database



    def search_object(
        self,
        label
    ):


        cursor = self.db.conn.execute(

        """

        SELECT *

        FROM objects

        WHERE label LIKE ?

        ORDER BY last_seen DESC

        LIMIT 1

        """,

        (
            f"%{label}%",

        )

        )


        return cursor.fetchone()
    
    def extract_object(question):


        words = (
            question
            .lower()
            .split()
        )


        objects=[

            "phone",
            "cup",
            "book",
            "keys",
            "laptop"

        ]


        for obj in objects:

            if obj in words:

                return obj



        return None