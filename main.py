from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import re
import sqlalchemytest as studb   # this is handling the SQL alchemy test.

app = FastAPI()

class Student(BaseModel):    # Base model for stud
    name : str
    regnumber : str
    age : int

db = {}   # fake db we  using now

# ---------------------------Application start -----------------------------------
# Home page
@app.get("/")
def homepage():
    return {"Message":"Welcome"}
# ----------------------------Registrations---------------------------------------
@app.post("/reg",status_code=201)
def registration(reg : Student):

    # 409 Error handling   # 409 means conflict with current state.
    if studb.registration_check(reg):
        raise HTTPException(status_code = 409, detail = "Why u registering again bro?")
    studb.register(reg)        # format : (name string primary key,regnumber string not null, age integer)
    return {"message":"registration Successful"}


##  --------------------Faculty facing section------------------------------------------------------------


#------------ Read------------------------------------
@app.get("/facultyfacing/allregs")       # All Registrations (In memory DB now)
def allreg():
    return studb.display_registrations()

@app.get("/adminpanel/eachreg/{regnum}")   # One registration view
def onereg(regnum : str):    
    if not studb.registration_check(regnum):  # checks for the student in db
        raise HTTPException(status_code=404,detail="cant find the student")
    return

# ------------------ Update----------------------
@app.put("/adminpanel/editstud/{regnum}",status_code=200)   
def update(regnum:int, stud : Student):
    if not studb.registration_check(regnum):
        raise HTTPException(status_code = 404,detail="No student with that regnum")
    # The real Update
    stdb.update(regn, stud)
    return "Updated"



# ---------------------- Delete-------------------
@app.delete("/faculty/student-regs/delete")
def deletestudent(regnum : str):
    
    if regnum == "all":   #  with the assumptions that not regular exp checking is done yet.
        studb.destroy_all_monsters()
        return {"message":"DB is empty, all registrations are gone"}
    if studb.registration_check(regnum):
                    raise HTTPExeption(status_code=404,detail="the kid's registration is not here doesnt exit")
    studb.delete(regnum)
    return "Hes gone, the child :",regnum          






    





