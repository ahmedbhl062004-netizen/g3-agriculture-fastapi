"""
Simple working version of G3 API
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
import uuid

from database import engine, SessionLocal, get_db
from database_models import Enqueteur as DBEnqueteur, Recensement as DBRecensement, ExploitationSurface as DBExploitationSurface
from models import *
from models.exploitation_surface import ExploitationSurface, ExploitationSurfaceCreate

app = FastAPI(
    title="Système G3 Agriculture Simple",
    description="Système de gestion agricole simple selon G3",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "API Système G3 Agriculture Simple", "version": "1.0.0"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

# Enquêteur endpoints
@app.post("/enqueteurs", response_model=Enqueteur)
async def create_enqueteur(enqueteur: EnqueteurCreate, db: Session = Depends(get_db)):
    db_enqueteur = DBEnqueteur(
        id_enqueteur=uuid.uuid4(),
        nom=enqueteur.nom,
        prenom=enqueteur.prenom,
        email=enqueteur.email,
        telephone=enqueteur.telephone,
        region=enqueteur.region,
        actif=True,
        created_at=datetime.utcnow(),
        password_hash="hashed_password"
    )
    db.add(db_enqueteur)
    db.commit()
    db.refresh(db_enqueteur)
    return db_enqueteur

@app.get("/enqueteurs", response_model=List[Enqueteur])
async def get_enqueteurs(db: Session = Depends(get_db)):
    return db.query(DBEnqueteur).all()

@app.get("/enqueteurs/{enqueteur_id}", response_model=Enqueteur)
async def get_enqueteur(enqueteur_id: str, db: Session = Depends(get_db)):
    enqueteur = db.query(DBEnqueteur).filter(DBEnqueteur.id_enqueteur == uuid.UUID(enqueteur_id)).first()
    if not enqueteur:
        raise HTTPException(status_code=404, detail="Enquêteur non trouvé")
    return enqueteur

# Recensement endpoints
@app.post("/recensements", response_model=Recensement)
async def create_recensement(recensement: RecensementCreate, db: Session = Depends(get_db)):
    db_recensement = DBRecensement(
        id_recensement=uuid.uuid4(),
        date_recensement=datetime.utcnow().date(),
        campagne_agricole=recensement.campagne_agricole,
        id_enqueteur=recensement.id_enqueteur,
        statut=recensement.statut,
        date_debut=recensement.date_debut,
        date_fin=recensement.date_fin,
        observations=recensement.observations,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(db_recensement)
    db.commit()
    db.refresh(db_recensement)
    return db_recensement

@app.get("/recensements", response_model=List[Recensement])
async def get_recensements(db: Session = Depends(get_db)):
    return db.query(DBRecensement).all()

@app.get("/recensements/{recensement_id}", response_model=Recensement)
async def get_recensement(recensement_id: str, db: Session = Depends(get_db)):
    recensement = db.query(DBRecensement).filter(DBRecensement.id_recensement == uuid.UUID(recensement_id)).first()
    if not recensement:
        raise HTTPException(status_code=404, detail="Recensement non trouvé")
    return recensement

# Exploitation Surface endpoints
@app.post("/exploitation-surfaces", response_model=ExploitationSurface)
async def create_exploitation_surface(exploitation_surface: ExploitationSurfaceCreate, db: Session = Depends(get_db)):
    db_exploitation_surface = DBExploitationSurface(
        id_exploitation_surface=uuid.uuid4(),
        id_recensement=exploitation_surface.id_recensement,
        created_at=datetime.utcnow()
    )
    db.add(db_exploitation_surface)
    db.commit()
    db.refresh(db_exploitation_surface)
    return db_exploitation_surface

@app.get("/exploitation-surfaces", response_model=List[ExploitationSurface])
async def get_exploitation_surfaces(db: Session = Depends(get_db)):
    return db.query(DBExploitationSurface).all()

@app.get("/exploitation-surfaces/{recensement_id}", response_model=List[ExploitationSurface])
async def get_exploitation_surfaces_by_recensement(recensement_id: str, db: Session = Depends(get_db)):
    return db.query(DBExploitationSurface).filter(DBExploitationSurface.id_recensement == uuid.UUID(recensement_id)).all()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
