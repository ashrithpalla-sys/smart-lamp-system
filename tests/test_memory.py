from app.memory.database import (
    MemoryDatabase
)



def test_database():

    db=MemoryDatabase(
        ":memory:"
    )


    db.add_object(

        "phone",

        .9,

        "desk"

    )


    result=db.conn.execute(

        "SELECT label FROM objects"

    ).fetchone()


    assert result[0]=="phone"