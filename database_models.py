"""
SQLAlchemy ORM models for G3 Simple System
"""

from sqlalchemy import Column, String, Boolean, DateTime, Float, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

Base = declarative_base()

class Enqueteur(Base):
    __tablename__ = "enqueteurs"
    
    id_enqueteur = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    email = Column(String(255), unique=True)
    telephone = Column(String(20))
    region = Column(String(100))
    actif = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    password_hash = Column(String(255))
    
    # Relationships
    recensements = relationship("Recensement", back_populates="enqueteur")

class Recensement(Base):
    __tablename__ = "recensements"
    
    id_recensement = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    date_recensement = Column(DateTime, nullable=False)
    campagne_agricole = Column(String(50), nullable=False)
    id_enqueteur = Column(UUID(as_uuid=True), ForeignKey("enqueteurs.id_enqueteur"))
    statut = Column(String(20), default="en_cours")
    date_debut = Column(DateTime)
    date_fin = Column(DateTime)
    observations = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    enqueteur = relationship("Enqueteur", back_populates="recensements")
    exploitation_surfaces = relationship("ExploitationSurface", back_populates="recensement")

class ExploitationSurface(Base):
    __tablename__ = "exploitation_surfaces"
    
    id_exploitation_surface = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    id_recensement = Column(UUID(as_uuid=True), ForeignKey("recensements.id_recensement"))
    
    # Superficie fields
    cultures_herbacees_sec_hectare = Column(Float)
    cultures_herbacees_sec_are = Column(Float)
    cultures_herbacees_irrig_hectare = Column(Float)
    cultures_herbacees_irrig_are = Column(Float)
    
    terres_au_repos_sec_hectare = Column(Float)
    terres_au_repos_sec_are = Column(Float)
    terres_au_repos_irrig_hectare = Column(Float)
    terres_au_repos_irrig_are = Column(Float)
    
    cultures_perennes_sec_hectare = Column(Float)
    cultures_perennes_sec_are = Column(Float)
    cultures_perennes_irrig_hectare = Column(Float)
    cultures_perennes_irrig_are = Column(Float)
    
    prairies_naturelles_sec_hectare = Column(Float)
    prairies_naturelles_sec_are = Column(Float)
    prairies_naturelles_irrig_hectare = Column(Float)
    prairies_naturelles_irrig_are = Column(Float)
    
    sau_hectare = Column(Float)
    sau_are = Column(Float)
    
    pacages_parcours_hectare = Column(Float)
    pacages_parcours_are = Column(Float)
    
    surfaces_improductives_hectare = Column(Float)
    surfaces_improductives_are = Column(Float)
    
    sat_hectare = Column(Float)
    sat_are = Column(Float)
    
    arbres_forets_hectare = Column(Float)
    arbres_forets_are = Column(Float)
    
    st_hectare = Column(Float)
    st_are = Column(Float)
    
    exploitation_un_seul_bloc = Column(Boolean)
    nombre_de_blocs = Column(Integer)
    
    indus_occupants = Column(Boolean)
    nombre_menages = Column(Integer)
    
    surface_batie_occupee = Column(Float)
    surface_non_batie_occupee_are = Column(Float)
    
    reseau_electrique = Column(Boolean)
    groupe_electrogene = Column(Boolean)
    energie_solaire = Column(Boolean)
    energie_eolienne = Column(Boolean)
    autres_sources_energie = Column(Boolean)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    recensement = relationship("Recensement", back_populates="exploitation_surfaces")

from datetime import datetime
