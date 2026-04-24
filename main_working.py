"""
WORKING G3 API - Simple and Functional
"""

from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

app = FastAPI(title="G3 Agriculture API", version="1.0.0")

# Simple in-memory storage
enqueteurs = []
recensements = []
cultures = []
arbres = []
superficies = []

# Pydantic models
class EnqueteurCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    telephone: Optional[str] = None

class Enqueteur(BaseModel):
    id: str
    nom: str
    prenom: str
    email: str
    telephone: Optional[str] = None
    created_at: str

class RecensementCreate(BaseModel):
    campagne_agricole: str
    id_enqueteur: str

class Recensement(BaseModel):
    id: str
    campagne_agricole: str
    id_enqueteur: str
    date_recensement: str
    statut: str

class CultureCreate(BaseModel):
    recensement_id: str
    type_culture: str
    surface: float

class Culture(BaseModel):
    id: str
    recensement_id: str
    type_culture: str
    surface: float

class ArbreCreate(BaseModel):
    recensement_id: str
    type_arbre: str
    nombre: int

class Arbre(BaseModel):
    id: str
    recensement_id: str
    type_arbre: str
    nombre: int

class SuperficieCreate(BaseModel):
    recensement_id: str
    type_superficie: str
    surface: float

class Superficie(BaseModel):
    id: str
    recensement_id: str
    type_superficie: str
    surface: float

# Endpoints
@app.get("/")
async def root():
    return {"message": "G3 Agriculture API", "status": "working"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

# Enquêteurs
@app.post("/enqueteurs", response_model=Enqueteur)
async def create_enqueteur(enqueteur: EnqueteurCreate):
    new_enqueteur = Enqueteur(
        id=str(uuid.uuid4()),
        nom=enqueteur.nom,
        prenom=enqueteur.prenom,
        email=enqueteur.email,
        telephone=enqueteur.telephone,
        created_at=datetime.now().isoformat()
    )
    enqueteurs.append(new_enqueteur)
    return new_enqueteur

@app.get("/enqueteurs", response_model=List[Enqueteur])
async def get_enqueteurs():
    return enqueteurs

@app.get("/enqueteurs/{enqueteur_id}", response_model=Enqueteur)
async def get_enqueteur(enqueteur_id: str):
    for enqueteur in enqueteurs:
        if enqueteur.id == enqueteur_id:
            return enqueteur
    return {"error": "Not found"}

# Recensements
@app.post("/recensements", response_model=Recensement)
async def create_recensement(recensement: RecensementCreate):
    new_recensement = Recensement(
        id=str(uuid.uuid4()),
        campagne_agricole=recensement.campagne_agricole,
        id_enqueteur=recensement.id_enqueteur,
        date_recensement=datetime.now().date().isoformat(),
        statut="en_cours"
    )
    recensements.append(new_recensement)
    return new_recensement

@app.get("/recensements", response_model=List[Recensement])
async def get_recensements():
    return recensements

# Cultures
@app.post("/cultures", response_model=Culture)
async def create_culture(culture: CultureCreate):
    new_culture = Culture(
        id=str(uuid.uuid4()),
        recensement_id=culture.recensement_id,
        type_culture=culture.type_culture,
        surface=culture.surface
    )
    cultures.append(new_culture)
    return new_culture

@app.get("/cultures", response_model=List[Culture])
async def get_cultures():
    return cultures

# Arbres
@app.post("/arbres", response_model=Arbre)
async def create_arbre(arbre: ArbreCreate):
    new_arbre = Arbre(
        id=str(uuid.uuid4()),
        recensement_id=arbre.recensement_id,
        type_arbre=arbre.type_arbre,
        nombre=arbre.nombre
    )
    arbres.append(new_arbre)
    return new_arbre

@app.get("/arbres", response_model=List[Arbre])
async def get_arbres():
    return arbres

# Superficies
@app.post("/superficies", response_model=Superficie)
async def create_superficie(superficie: SuperficieCreate):
    new_superficie = Superficie(
        id=str(uuid.uuid4()),
        recensement_id=superficie.recensement_id,
        type_superficie=superficie.type_superficie,
        surface=superficie.surface
    )
    superficies.append(new_superficie)
    return new_superficie

@app.get("/superficies", response_model=List[Superficie])
async def get_superficies():
    return superficies

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)
