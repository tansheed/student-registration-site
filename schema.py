from pydantic import BaseModel


class student(BaseModel):  # Must be a better way
    name : str
    regnum : str
    age : int
