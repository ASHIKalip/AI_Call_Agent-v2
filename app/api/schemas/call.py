from pydantic import BaseModel

class CallCreate(BaseModel):
    from_number: str
    to_number: str

class CallOut(BaseModel):
    id: int
    from_number: str
    to_number: str
    status: str

    class Config:
        from_attributes = True
