"""
Models pour les superficies - G3 Simple (Compatible avec base de données originale)
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import uuid

class SuperficieBase(BaseModel):
    id: uuid.UUID
    recensement_id: uuid.UUID
    type_superficie_id: int
    surface_sec: Optional[float] = None
    surface_irrigue: Optional[float] = None

class SuperficieCreate(SuperficieBase):
    pass

class Superficie(SuperficieBase):
    id: uuid.UUID
    
    class Config:
        from_attributes = True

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
