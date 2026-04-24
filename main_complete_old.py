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
type_cultures = []
type_arbres = []
type_superficies = []

# Initialize with sample data immediately
def initialize_sample_data():
    global type_cultures, type_arbres, type_superficies, cultures, arbres, superficies, recensements
    
    # Add sample type cultures from database
    if not type_cultures:
        sample_cultures = [
            TypeCulture(id=1, categorie_id=1, nom_fr="Blé dur", nom_ar="Durum wheat"),
            TypeCulture(id=2, categorie_id=1, nom_fr="Blé tendre", nom_ar="Soft wheat"),
            TypeCulture(id=3, categorie_id=1, nom_fr="Orge", nom_ar="Barley"),
            TypeCulture(id=4, categorie_id=1, nom_fr="Avoine", nom_ar="Oats"),
            TypeCulture(id=5, categorie_id=1, nom_fr="Maïs grain", nom_ar="Corn grain"),
            TypeCulture(id=6, categorie_id=2, nom_fr="Pois chiche", nom_ar="Chickpeas"),
            TypeCulture(id=7, categorie_id=2, nom_fr="Lentilles", nom_ar="Lentils"),
            TypeCulture(id=8, categorie_id=2, nom_fr="Fève", nom_ar="Fava beans"),
        ]
        type_cultures.extend(sample_cultures)
    
    # Add sample type arbres from database
    if not type_arbres:
        sample_arbres = [
            TypeArbre(id=1, nom_fr="Olivier", nom_ar="Olive tree"),
            TypeArbre(id=2, nom_fr="Figuier", nom_ar="Fig tree"),
            TypeArbre(id=3, nom_fr="Agrumes", nom_ar="Citrus"),
            TypeArbre(id=4, nom_fr="Pommier", nom_ar="Apple tree"),
            TypeArbre(id=5, nom_fr="Amandier", nom_ar="Almond tree"),
            TypeArbre(id=6, nom_fr="Palmier dattier", nom_ar="Date palm"),
            TypeArbre(id=7, nom_fr="Grenadier", nom_ar="Pomegranate"),
        ]
        type_arbres.extend(sample_arbres)
    
    # Add sample type superficies from database
    if not type_superficies:
        sample_superficies = [
            TypeSuperficie(id=1, nom_fr="Cultures herbacées", nom_ar="Herbaceous crops", categorie="SAU"),
            TypeSuperficie(id=2, nom_fr="Terres en jachère", nom_ar="Fallow land", categorie="SAU"),
            TypeSuperficie(id=3, nom_fr="Cultures pérennes", nom_ar="Permanent crops", categorie="SAU"),
            TypeSuperficie(id=4, nom_fr="Prairies naturelles", nom_ar="Natural meadows", categorie="SAU"),
            TypeSuperficie(id=5, nom_fr="Pacages et parcours", nom_ar="Pastures", categorie="SAT"),
            TypeSuperficie(id=6, nom_fr="Surfaces improductives", nom_ar="Unproductive surfaces", categorie="SAT"),
        ]
        type_superficies.extend(sample_superficies)
    
    # Add sample recensement for testing
    if not recensements:
        sample_recensement = Recensement(
            id=str(uuid.uuid4()),
            campagne_agricole="2025",
            id_enqueteur="test-enqueteur-1",
            date_recensement="2025-01-15",
            statut="en_cours"
        )
        recensements.append(sample_recensement)
        
        # Add sample cultures linked to recensement
        sample_cultures_data = [
            Culture(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_culture="Blé dur", surface=5.2),
            Culture(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_culture="Orge", surface=3.1),
            Culture(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_culture="Pois chiche", surface=1.5),
        ]
        cultures.extend(sample_cultures_data)
        
        # Add sample arbres linked to recensement
        sample_arbres_data = [
            Arbre(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_arbre="Olivier", nombre=150),
            Arbre(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_arbre="Figuier", nombre=25),
            Arbre(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_arbre="Amandier", nombre=45),
        ]
        arbres.extend(sample_arbres_data)
        
        # Add sample superficies linked to recensement
        sample_superficies_data = [
            Superficie(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_superficie="Cultures herbacées", surface=8.5),
            Superficie(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_superficie="Terres en jachère", surface=2.0),
            Superficie(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_superficie="Prairies naturelles", surface=3.2),
        ]
        superficies.extend(sample_superficies_data)

# Initialize data on startup
initialize_sample_data()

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

# Type endpoints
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
    # Add sample type cultures from database
    sample_cultures = [
        TypeCulture(id=1, categorie_id=1, nom_fr="Blé dur", nom_ar="Durum wheat"),
        TypeCulture(id=2, categorie_id=1, nom_fr="Blé tendre", nom_ar="Soft wheat"),
        TypeCulture(id=3, categorie_id=1, nom_fr="Orge", nom_ar="Barley"),
        TypeCulture(id=4, categorie_id=1, nom_fr="Avoine", nom_ar="Oats"),
        TypeCulture(id=5, categorie_id=1, nom_fr="Maïs grain", nom_ar="Corn grain"),
        TypeCulture(id=6, categorie_id=2, nom_fr="Pois chiche", nom_ar="Chickpeas"),
        TypeCulture(id=7, categorie_id=2, nom_fr="Lentilles", nom_ar="Lentils"),
        TypeCulture(id=8, categorie_id=2, nom_fr="Fève", nom_ar="Fava beans"),
    ]
    type_cultures.extend(sample_cultures)
    
    # Add sample type arbres from database
    sample_arbres = [
        TypeArbre(id=1, nom_fr="Olivier", nom_ar="Olive tree"),
        TypeArbre(id=2, nom_fr="Figuier", nom_ar="Fig tree"),
        TypeArbre(id=3, nom_fr="Agrumes", nom_ar="Citrus"),
        TypeArbre(id=4, nom_fr="Pommier", nom_ar="Apple tree"),
        TypeArbre(id=5, nom_fr="Amandier", nom_ar="Almond tree"),
        TypeArbre(id=6, nom_fr="Palmier dattier", nom_ar="Date palm"),
        TypeArbre(id=7, nom_fr="Grenadier", nom_ar="Pomegranate"),
    ]
    type_arbres.extend(sample_arbres)
    
    # Add sample type superficies from database
    sample_superficies = [
        TypeSuperficie(id=1, nom_fr="Cultures herbacées", nom_ar="Herbaceous crops", categorie="SAU"),
        TypeSuperficie(id=2, nom_fr="Terres en jachère", nom_ar="Fallow land", categorie="SAU"),
        TypeSuperficie(id=3, nom_fr="Cultures pérennes", nom_ar="Permanent crops", categorie="SAU"),
        TypeSuperficie(id=4, nom_fr="Prairies naturelles", nom_ar="Natural meadows", categorie="SAU"),
        TypeSuperficie(id=5, nom_fr="Pacages et parcours", nom_ar="Pastures", categorie="SAT"),
        TypeSuperficie(id=6, nom_fr="Surfaces improductives", nom_ar="Unproductive surfaces", categorie="SAT"),
    ]
    type_superficies.extend(sample_superficies)
    
    # Add sample recensement for testing
    sample_recensement = Recensement(
        id=str(uuid.uuid4()),
        campagne_agricole="2025",
        id_enqueteur="test-enqueteur-1",
        date_recensement="2025-01-15",
        statut="en_cours"
    )
    recensements.append(sample_recensement)
    
    # Add sample cultures linked to recensement
    sample_cultures_data = [
        Culture(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_culture="Blé dur", surface=5.2),
        Culture(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_culture="Orge", surface=3.1),
        Culture(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_culture="Pois chiche", surface=1.5),
    ]
    cultures.extend(sample_cultures_data)
    
    # Add sample arbres linked to recensement
    sample_arbres_data = [
        Arbre(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_arbre="Olivier", nombre=150),
        Arbre(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_arbre="Figuier", nombre=25),
        Arbre(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_arbre="Amandier", nombre=45),
    ]
    arbres.extend(sample_arbres_data)
    
    # Add sample superficies linked to recensement
    sample_superficies_data = [
        Superficie(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_superficie="Cultures herbacées", surface=8.5),
        Superficie(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_superficie="Terres en jachère", surface=2.0),
        Superficie(id=str(uuid.uuid4()), recensement_id=sample_recensement.id, type_superficie="Prairies naturelles", surface=3.2),
    ]
    superficies.extend(sample_superficies_data)
    
    return {"message": "Data initialized successfully", "counts": {
        "type_cultures": len(type_cultures),
        "type_arbres": len(type_arbres),
        "type_superficies": len(type_superficies),
        "cultures": len(cultures),
        "arbres": len(arbres),
        "superficies": len(superficies),
        "recensements": len(recensements)
    }}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)
