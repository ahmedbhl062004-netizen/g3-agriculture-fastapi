"""
Type Culture Models - G3 Simple
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class TypeCultureBase(BaseModel):
    id: int
    categorie_id: int
    nom_fr: str
    nom_ar: str

class TypeCultureCreate(TypeCultureBase):
    pass

class TypeCulture(TypeCultureBase):
    id: int
    
    class Config:
        from_attributes = True

class CategorieCultureBase(BaseModel):
    id: int
    nom_fr: str
    nom_ar: str

class CategorieCultureCreate(CategorieCultureBase):
    pass

class CategorieCulture(CategorieCultureBase):
    id: int
    
    class Config:
        from_attributes = True
