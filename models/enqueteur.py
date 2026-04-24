"""
Models pour les enquêteurs - G3 Simple (Compatible avec base de données originale)
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import uuid

class EnqueteurBase(BaseModel):
    id_enqueteur: uuid.UUID
    nom: str
    prenom: str
    email: Optional[str] = None
    telephone: Optional[str] = None
    region: Optional[str] = None
    actif: bool = True
    created_at: datetime

class EnqueteurCreate(BaseModel):
    nom: str
    prenom: str
    email: Optional[str] = None
    password: str
    telephone: Optional[str] = None
    region: Optional[str] = None

class Enqueteur(EnqueteurBase):
    id_enqueteur: uuid.UUID
    
    class Config:
        from_attributes = True
