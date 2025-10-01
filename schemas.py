from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    date: Optional[datetime.date]=None
    address: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    date: Optional[datetime.date]=None
    address: Optional[str]=None
    class Config:
        from_attributes = True


class Test(BaseModel):
    name: Optional[str]=None


class ReadTest(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True




class PutStudentsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    date: Optional[Any]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    date: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True

