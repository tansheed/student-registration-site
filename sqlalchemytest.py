from sqlalchemy import create_engine, text#, session
from sqlalchemy.orm import Session
from pydantic import BaseModel
from schema import registered_student student


#Create the  "Engine" Instance
engine = create_engine("sqlite+pysqlite:///studentdb.db",echo = True)  # we usually pass an endpoint to the db 


##   Lets Make crud

# -------------- Student Facing  --------------------------
# Create (Register)
def create_registration(reg : student):
    with engine.begin() as conn:    # code store :ALTER studentRegs (name string primary key,regnumber string not null, age integer) 
        regnum = reg.regnum
        name = reg.name  
        age = reg.age               # alter it to regnumber as primary key
        # conn.execute(text("""         
        # """))
        conn.execute(text("""INSERT INTO studentRegs (name,regnumber,age) VALUES (:n,:r,:a)"""),[{"n":name,"r":regnum,"a":age}]) 
    

# -------------------------Admin Facing ------------------------


# -------------Read -------
#All Registrations
def get_all_registrations():
    with engine.begin() as conn:
        return conn.execute(text("""SELECT * FROM studentRegs""")).mappings().all()

#sees if it exists in the first place or not
def check_registration(regnum: str) -> bool:   ##  this func is AI gen, Once see what this means
    with Session(engine) as conn:
        result = conn.execute(
            text("""
                SELECT EXISTS (
                    SELECT 1
                    FROM studentRegs
                    WHERE regnumber = :r
                )
            """),
            {"r": regnum}
        ).scalar()    # scalar = ?
    return bool(result)

#One registration
def get_registration(regnum : str):
    with engine.begin() as conn:
        conn.execute(text("""
                select * from studentRegs where regnumber = :regnum
        """),[{"regnum":regnum}])


#--------- UPDATE-------------
# Done Now.
def update_registration(student : student):
    with engine.begin() as conn:
        conn.execute(text("""
                update studentRegs
                set name = :n, regnumber = :r, age = :a
                where regnumber = :r
        """),[{"name":student.name,"r":student.regnumber,"a":student.age},])

# -------------Delete -------
def delete(regnum : str):
    with engine.begin() as conn:
        conn.execute(test("DELETE FROM studentRegs where regnumber = :regnum"),[{"regnum": regnum}])


def destroy_all_monsters():
    with engine.begin() as conn:
        conn.execute(text("delete from studentRegs"))  # SQL lite doesnt allow for Tuncate. 
        




# Just a dummy practice!! no need to commit

innerjoin = text("""
    select column1, column 2
    from table1 inner join table2 
        on mytable.id = another.id
    

""")

