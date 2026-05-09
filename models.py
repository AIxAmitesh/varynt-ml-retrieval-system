from pydantic import BaseModel

class QueryInput(BaseModel):
    query: str

class StoreInput(BaseModel):
    text: str