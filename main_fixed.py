"""
Main application for G3 Simple System - Fixed Version
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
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
    import uuid
    
    db_enqueteur = DBEnqueteur(
        id_enqueteur=uuid.uuid4(),
        nom=enqueteur.nom,
        prenom=enqueteur.prenom,
        email=enqueteur.email,
        telephone=enqueteur.telephone,
        region=enqueteur.region,
        actif=True,
        created_at=datetime.utcnow(),
        password_hash="hashed_password"  # TODO: Implement hashing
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
    import uuid
    enqueteur = db.query(DBEnqueteur).filter(DBEnqueteur.id_enqueteur == uuid.UUID(enqueteur_id)).first()
    if not enqueteur:
        raise HTTPException(status_code=404, detail="Enquêteur non trouvé")
    return enqueteur

# Recensement endpoints
@app.post("/recensements", response_model=Recensement)
async def create_recensement(recensement: RecensementCreate, db: Session = Depends(get_db)):
    import uuid
    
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
    import uuid
    recensement = db.query(DBRecensement).filter(DBRecensement.id_recensement == uuid.UUID(recensement_id)).first()
    if not recensement:
        raise HTTPException(status_code=404, detail="Recensement non trouvé")
    return recensement

# Exploitation Surface endpoints
@app.post("/exploitation-surfaces", response_model=ExploitationSurface)
async def create_exploitation_surface(exploitation_surface: ExploitationSurfaceCreate, db: Session = Depends(get_db)):
    import uuid
    
    db_exploitation_surface = DBExploitationSurface(
        id_exploitation_surface=uuid.uuid4(),
        id_recensement=exploitation_surface.id_recensement,
        # Add all the fields from the model
        cultures_herbacees_sec_hectare=exploitation_surface.cultures_herbacees_sec_hectare,
        cultures_herbacees_sec_are=exploitation_surface.cultures_herbacees_sec_are,
        cultures_herbacees_irrig_hectare=exploitation_surface.cultures_herbacees_irrig_hectare,
        cultures_herbacees_irrig_are=exploitation_surface.cultures_herbacees_irrig_are,
        terres_au_repos_sec_hectare=exploitation_surface.terres_au_repos_sec_hectare,
        terres_au_repos_sec_are=exploitation_surface.terres_au_repos_sec_are,
        terres_au_repos_irrig_hectare=exploitation_surface.terres_au_repos_irrig_hectare,
        terres_au_repos_irrig_are=exploitation_surface.terres_au_repos_irrig_are,
        cultures_perennes_sec_hectare=exploitation_surface.cultures_perennes_sec_hectare,
        cultures_perennes_sec_are=exploitation_surface.cultures_perennes_sec_are,
        cultures_perennes_irrig_hectare=exploitation_surface.cultures_perennes_irrig_hectare,
        cultures_perennes_irrig_are=exploitation_surface.cultures_perennes_irrig_are,
        prairies_naturelles_sec_hectare=exploitation_surface.prairies_naturelles_sec_hectare,
        prairies_naturelles_sec_are=exploitation_surface.prairies_naturelles_sec_are,
        prairies_naturelles_irrig_hectare=exploitation_surface.prairies_naturelles_irrig_hectare,
        prairies_naturelles_irrig_are=exploitation_surface.prairies_naturelles_irrig_are,
        sau_hectare=exploitation_surface.sau_hectare,
        sau_are=exploitation_surface.sau_are,
        pacages_parcours_hectare=exploitation_surface.pacages_parcours_hectare,
        pacages_parcours_are=exploitation_surface.pacages_parcours_are,
        surfaces_improductives_hectare=exploitation_surface.surfaces_improductives_hectare,
        surfaces_improductives_are=exploitation_surface.surfaces_improductives_are,
        sat_hectare=exploitation_surface.sat_hectare,
        sat_are=exploitation_surface.sat_are,
        arbres_forets_hectare=exploitation_surface.arbres_forets_hectare,
        arbres_forets_are=exploitation_surface.arbres_forets_are,
        st_hectare=exploitation_surface.st_hectare,
        st_are=exploitation_surface.st_are,
        exploitation_un_seul_bloc=exploitation_surface.exploitation_un_seul_bloc,
        nombre_de_blocs=exploitation_surface.nombre_de_blocs,
        indus_occupants=exploitation_surface.indus_occupants,
        nombre_menages=exploitation_surface.nombre_menages,
        surface_batie_occupee=exploitation_surface.surface_batie_occupee,
        surface_non_batie_occupee_are=exploitation_surface.surface_non_batie_occupee_are,
        reseau_electrique=exploitation_surface.reseau_electrique,
        groupe_electrogene=exploitation_surface.groupe_electrogene,
        energie_solaire=exploitation_surface.energie_solaire,
        energie_eolienne=exploitation_surface.energie_eolienne,
        autres_sources_energie=exploitation_surface.autres_sources_energie,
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
    import uuid
    return db.query(DBExploitationSurface).filter(DBExploitationSurface.id_recensement == uuid.UUID(recensement_id)).all()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
