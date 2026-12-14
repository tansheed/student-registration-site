from sqlalchemy import create_engine, text
from pydantic import BaseModel



class student(BaseModel):  # Must be a better way
    name : str
    regnumber : str
    age : int


#Create the  "Engine" Instance
engine = create_engine("sqlite+pysqlite:///studentdb.db",echo = True)  # we usually pass an endpoint to the db 


# -------------- Student Facing  --------------------------
# Create (Register)
def register(reg : student):
    with engine.begin() as conn: 
        regnum = reg.regnumber 
        name = reg.name  
        age = reg.age    
        conn.execute(text("""         
        CREATE TABLE IF NOT EXISTS studentRegs (name string primary key,regnumber string not null, age integer)
        """))
        conn.execute(text("""INSERT INTO studentRegs (name,regnumber,age) VALUES (:n,:r,:a)"""),[{"n":name,"r":regnum,"a":age}]) 
        


# -------------------------Admin Facing ------------------------

##   Lets Make crud
# 


# -------------Read -------
def display_registrations():
    with engine.begin() as conn:
        return conn.execute(text("""SELECT * FROM studentRegs""")).mappings().all()

def registration_check(regnum: str) -> bool:                           ##  this func is AI gen, Once see what this means
    with engine.connect() as conn:
        result = conn.execute(
            text("""
                SELECT EXISTS (
                    SELECT 1
                    FROM studentRegs
                    WHERE regnumber = :r
                )
            """),
            {"r": regnum}
        ).scalar()

    return bool(result)

def display_registration(regnum : str):
    with engine.begin() as conn:
        conn.execute(text("""
                select * from studentRegs where regnumber = :regnum
        """),[{"regnum":regnum}])

#--------- UPDATE-------------
# not finished 
def update(regnum : str, details : student):
    with engine.begin() as conn:           #  dummy code, write real one here
        conn.execute(text("""
                select * from studentRegs where regnumber = :regnum

        """),[{"regnum":regnum},])

# -------------Delete -------

def delete(regnum : str):
    with engine.begin() as conn:
        conn.execute(test("DELETE FROM studentRegs where regnumber = :regnum"),[{"regnum": regnum}])

def destroy_all_monsters():
    with engine.begin() as conn:
        conn.execute(text("delete from studentRegs"))
        


