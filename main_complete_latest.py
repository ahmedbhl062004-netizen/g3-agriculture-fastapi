"""
G3 Agriculture API - Original Working Version
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

app = FastAPI(title="G3 Agriculture API", version="1.0.0")

# In-memory storage
enqueteurs = []
recensements = []
cultures = []
arbres = []
superficies = []
type_cultures = []
type_arbres = []
type_superficies = []

# ============= MODELS =============
class Enqueteur(BaseModel):
    id: str
    nom: str
    prenom: str
    email: str
    telephone: Optional[str] = None
    region: Optional[str] = None
    actif: bool = True
    created_at: str

class EnqueteurCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    telephone: Optional[str] = None
    region: Optional[str] = None

class Recensement(BaseModel):
    id: str
    campagne_agricole: str
    id_enqueteur: str
    statut: str = "en_cours"
    date_debut: Optional[str] = None
    date_fin: Optional[str] = None
    observations: Optional[str] = None
    created_at: str

class RecensementCreate(BaseModel):
    campagne_agricole: str
    id_enqueteur: str
    statut: str = "en_cours"
    date_debut: Optional[str] = None
    date_fin: Optional[str] = None
    observations: Optional[str] = None

class Culture(BaseModel):
    id: str
    recensement_id: str
    type_culture_id: int
    surface: float

class CultureCreate(BaseModel):
    recensement_id: str
    type_culture_id: int
    surface: float

class Arbre(BaseModel):
    id: str
    recensement_id: str
    type_arbre_id: int
    nombre: int

class ArbreCreate(BaseModel):
    recensement_id: str
    type_arbre_id: int
    nombre: int

class Superficie(BaseModel):
    id: str
    recensement_id: str
    type_superficie_id: int
    surface_sec: float
    surface_irrigue: float

class SuperficieCreate(BaseModel):
    recensement_id: str
    type_superficie_id: int
    surface_sec: float
    surface_irrigue: float

class TypeCulture(BaseModel):
    id: int
    categorie_id: int
    nom_fr: str
    nom_ar: str

class TypeArbre(BaseModel):
    id: int
    nom_fr: str
    nom_ar: str

class TypeSuperficie(BaseModel):
    id: int
    nom_fr: str
    nom_ar: str
    categorie: str

# ============= ENDPOINTS =============
@app.get("/")
async def root():
    return {"message": "G3 Agriculture API", "version": "1.0.0"}

@app.post("/enqueteurs", response_model=Enqueteur)
async def create_enqueteur(enqueteur: EnqueteurCreate):
    new_enqueteur = Enqueteur(
        id=str(uuid.uuid4()),
        nom=enqueteur.nom,
        prenom=enqueteur.prenom,
        email=enqueteur.email,
        telephone=enqueteur.telephone,
        region=enqueteur.region,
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
    raise HTTPException(status_code=404, detail="Enqueteur not found")

@app.post("/recensements", response_model=Recensement)
async def create_recensement(recensement: RecensementCreate):
    new_recensement = Recensement(
        id=str(uuid.uuid4()),
        campagne_agricole=recensement.campagne_agricole,
        id_enqueteur=recensement.id_enqueteur,
        statut=recensement.statut,
        date_debut=recensement.date_debut,
        date_fin=recensement.date_fin,
        observations=recensement.observations,
        created_at=datetime.now().isoformat()
    )
    recensements.append(new_recensement)
    return new_recensement

@app.get("/recensements", response_model=List[Recensement])
async def get_recensements():
    return recensements

@app.post("/cultures", response_model=Culture)
async def create_culture(culture: CultureCreate):
    new_culture = Culture(
        id=str(uuid.uuid4()),
        recensement_id=culture.recensement_id,
        type_culture_id=culture.type_culture_id,
        surface=culture.surface
    )
    cultures.append(new_culture)
    return new_culture

@app.get("/cultures", response_model=List[Culture])
async def get_cultures():
    return cultures

@app.post("/arbres", response_model=Arbre)
async def create_arbre(arbre: ArbreCreate):
    new_arbre = Arbre(
        id=str(uuid.uuid4()),
        recensement_id=arbre.recensement_id,
        type_arbre_id=arbre.type_arbre_id,
        nombre=arbre.nombre
    )
    arbres.append(new_arbre)
    return new_arbre

@app.get("/arbres", response_model=List[Arbre])
async def get_arbres():
    return arbres

@app.post("/superficies", response_model=Superficie)
async def create_superficie(superficie: SuperficieCreate):
    new_superficie = Superficie(
        id=str(uuid.uuid4()),
        recensement_id=superficie.recensement_id,
        type_superficie_id=superficie.type_superficie_id,
        surface_sec=superficie.surface_sec,
        surface_irrigue=superficie.surface_irrigue
    )
    superficies.append(new_superficie)
    return new_superficie

@app.get("/superficies", response_model=List[Superficie])
async def get_superficies():
    return superficies

@app.get("/type-cultures", response_model=List[TypeCulture])
async def get_type_cultures():
    return type_cultures

@app.get("/type-arbres", response_model=List[TypeArbre])
async def get_type_arbres():
    return type_arbres

@app.get("/type-superficies", response_model=List[TypeSuperficie])
async def get_type_superficies():
    return type_superficies

@app.post("/init-data")
async def init_data():
    # Add sample data
    sample_cultures = [
        TypeCulture(id=1, categorie_id=1, nom_fr="Blé dur", nom_ar="Durum wheat"),
        TypeCulture(id=2, categorie_id=1, nom_fr="Orge", nom_ar="Barley"),
        TypeCulture(id=3, categorie_id=2, nom_fr="Pois chiche", nom_ar="Chickpeas"),
        TypeCulture(id=4, categorie_id=2, nom_fr="Lentilles", nom_ar="Lentils")
    ]
    type_cultures.extend(sample_cultures)
    
    sample_arbres = [
        TypeArbre(id=1, nom_fr="Olivier", nom_ar="Olive"),
        TypeArbre(id=2, nom_fr="Figuier", nom_ar="Fig"),
        TypeArbre(id=3, nom_fr="Amandier", nom_ar="Almond"),
        TypeArbre(id=4, nom_fr="Pommier", nom_ar="Apple")
    ]
    type_arbres.extend(sample_arbres)
    
    sample_superficies = [
        TypeSuperficie(id=1, nom_fr="Cultures herbacées", nom_ar="Herbaceous", categorie="SAU"),
        TypeSuperficie(id=2, nom_fr="Terres en jachère", nom_ar="Fallow land", categorie="SAU"),
        TypeSuperficie(id=3, nom_fr="Prairies naturelles", nom_ar="Natural meadows", categorie="SAU"),
        TypeSuperficie(id=4, nom_fr="Pacages et parcours", nom_ar="Pastures", categorie="SAT")
    ]
    type_superficies.extend(sample_superficies)
    
    return {"message": "Data initialized successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8006)
