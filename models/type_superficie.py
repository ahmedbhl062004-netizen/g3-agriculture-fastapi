"""
Type Superficie Models - G3 Simple
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class TypeSuperficieBase(BaseModel):
    id: int
    nom_fr: str
    nom_ar: str
    categorie: str

class TypeSuperficieCreate(TypeSuperficieBase):
    pass

class TypeSuperficie(TypeSuperficieBase):
    id: int
    
    class Config:
        from_attributes = True
