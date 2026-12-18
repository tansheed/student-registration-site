from pydantic import BaseModel, Field


class registered_student(BaseModel):  # Base Model For Registrations
    name : str = Field(min_length = 3, description = "Name of the Student Registering", )
    regnum : str  = Field(max_length = 5)
    age : int = Field(gt = 0, lt = 100)
    #Will make it work in the next version:
    #teammate: bool
    #team : str | None Field(default = None, min_length=2)

     
    

