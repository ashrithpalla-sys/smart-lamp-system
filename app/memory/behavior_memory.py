from datetime import datetime



class BehaviorMemory:


    def __init__(
        self,
        database
    ):

        self.db=database



    def record(
        self,
        action,
        result
    ):


        self.db.conn.execute(

        """

        INSERT INTO behavior

        VALUES(NULL,?,?,?)

        """,

        (

            action,

            result,

            datetime.now().isoformat()

        )

        )


        self.db.conn.commit()



    def success_rate(
        self,
        action
    ):


        cursor=self.db.conn.execute(

        """

        SELECT result

        FROM behavior

        WHERE action=?

        """,

        (action,)

        )


        results=cursor.fetchall()


        if not results:

            return 0



        successes=sum(

            r[0]=="positive"

            for r in results

        )


        return successes/len(results)