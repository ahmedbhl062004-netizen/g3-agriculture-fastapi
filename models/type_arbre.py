"""
Type Arbre Models - G3 Simple
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class TypeArbreBase(BaseModel):
    id: int
    nom_fr: str
    nom_ar: str

class TypeArbreCreate(TypeArbreBase):
    pass

class TypeArbre(TypeArbreBase):
    id: int
    
    class Config:
        from_attributes = True
