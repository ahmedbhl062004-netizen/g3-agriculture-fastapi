"""
Models pour les recensements - G3 Simple (Compatible avec base de données originale)
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime
import uuid

class RecensementBase(BaseModel):
    id_recensement: uuid.UUID
    date_recensement: date
    campagne_agricole: str
    id_enqueteur: uuid.UUID
    statut: str
    date_debut: Optional[date] = None
    date_fin: Optional[date] = None
    observations: Optional[str] = None
    created_at: datetime
    updated_at: datetime

class RecensementCreate(BaseModel):
    campagne_agricole: str
    id_enqueteur: uuid.UUID
    statut: str = "en_cours"
    date_debut: Optional[date] = None
    date_fin: Optional[date] = None
    observations: Optional[str] = None

class Recensement(RecensementBase):
    id_recensement: uuid.UUID
    
    class Config:
        from_attributes = True
