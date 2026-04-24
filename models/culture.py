"""
Models pour les cultures - G3 Simple (Compatible avec base de données originale)
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import uuid

class CultureBase(BaseModel):
    id: uuid.UUID
    recensement_id: uuid.UUID
    type_culture_id: int
    surface_sec: Optional[float] = None
    surface_irrigue: Optional[float] = None
    surface_intercalaire: Optional[float] = None

class CultureCreate(CultureBase):
    pass

class Culture(CultureBase):
    id: uuid.UUID
    
    class Config:
        from_attributes = True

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
