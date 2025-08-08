#Entry points
from pydantic import BaseModel
from typing import Optional

#models.py
class Book(BaseModel):
    id: int
    title: str
    author: str
    description: Optional[str] = None