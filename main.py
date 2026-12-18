from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import re
import sqlalchemytest as studb   # this is handling the SQL alchemy test.
from schema import registered_student as student

app = FastAPI()

# class student(BaseModel):    # Base model for stud
#     name : str
#     regnum : str
#     age : int

db = {}   # fake db we  using now

# ---------------------------Application start -----------------------------------
# Home page
@app.get("/")
def homepage():
    return {"Message":"Welcome"}
# ----------------------------Registrations---------------------------------------
@app.post("/reg",status_code=201)
def post_registration(reg : student):

    # 409 Error handling   # 409 means conflict with current state.
    if studb.check_registration(reg.regnum):
        raise HTTPException(status_code = 409, detail = "Why u registering again bro?")
    studb.create_registration(reg)        # format : (name string primary key,regnumber string not null, age integer)
    return {"message":"registration Successful"}


##  -------------------- facing section------------------------------------------------------------

#------------ Read------------------------------------
@app.get("/facultyfacing/allregs")       # All Registrations (In memory DB now)
def allreg():
    return studb.get_all_registrations()

@app.get("/adminpanel/eachreg/{regnum}")   # One registration view
def onereg(regnum : str):    
    if not studb.check_registration(regnum):  # checks for the student in db
        raise HTTPException(status_code=404,detail="cant find the student")
    studb.get_registration(regnum : str)
    return

# ------------------ Update----------------------
@app.put("/adminpanel/editstud/",status_code=200)   
def update(stud : student):
    if not studb.check_registration(stud.regnum):
        raise HTTPException(status_code = 404,detail="No student with that regnum")
    # The real Update
    studb.update_registration(stud)
    return {"message":"Updated"}

# ---------------------- Delete-------------------
@app.delete("/faculty/student-regs/delete")
def deletestudent(regnum : str):    
    if regnum == "all":   #  with the assumptions that not regular exp checking is done yet.
        studb.destroy_all_monsters()
        return {"message":"DB is empty, all registrations are gone"}
    if not studb.check_registration(regnum):
            raise HTTPException(status_code=404,detail="the kid's registration is not here doesnt exit")
    studb.delete(regnum)
    return {"message":"Deleted the Record of student ","regnum":regnum}          








    





