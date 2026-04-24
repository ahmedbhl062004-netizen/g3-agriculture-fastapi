"""
Models pour les arbres - G3 Simple (Compatible avec base de données originale)
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import uuid

class ArbreBase(BaseModel):
    id: uuid.UUID
    recensement_id: uuid.UUID
    type_arbre_id: int
    nombre: int

class ArbreCreate(ArbreBase):
    pass

class Arbre(ArbreBase):
    id: uuid.UUID
    
    class Config:
        from_attributes = True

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
