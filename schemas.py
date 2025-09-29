from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Entries(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    event_date: Optional[datetime.date]=None


class ReadEntries(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    event_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True




class PostEntries(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    event_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutEntriesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    event_date: Optional[Any]=None

    class Config:
        from_attributes = True

