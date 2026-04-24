"""
COMPLETE G3 API - All Models and Endpoints
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

app = FastAPI(title="G3 Agriculture Complete API", version="1.0.0")

# In-memory storage
enqueteurs = []
recensements = []
cultures = []
arbres = []
superficies = []
type_cultures = []
type_arbres = []
type_superficies = []

# ============= ENQUÊTEUR MODELS =============
class EnqueteurCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    telephone: Optional[str] = None
    region: Optional[str] = None

class Enqueteur(BaseModel):
    id_enqueteur: str
    nom: str
    prenom: str
    email: str
    telephone: Optional[str] = None
    region: Optional[str] = None
    actif: bool = True
    created_at: str

# ============= RECENSEMENT MODELS =============
class RecensementCreate(BaseModel):
    campagne_agricole: str
    id_enqueteur: str
    statut: str = "en_cours"
    date_debut: Optional[str] = None
    date_fin: Optional[str] = None
    observations: Optional[str] = None

class Recensement(BaseModel):
    id_recensement: str
    date_recensement: str
    campagne_agricole: str
    id_enqueteur: str
    statut: str
    date_debut: Optional[str] = None
    date_fin: Optional[str] = None
    observations: Optional[str] = None
    created_at: str
    updated_at: str

# ============= TYPE CULTURE MODELS =============
class TypeCultureCreate(BaseModel):
    categorie_id: int
    nom_fr: str
    nom_ar: str

class TypeCulture(BaseModel):
    id: int
    categorie_id: int
    nom_fr: str
    nom_ar: str

# ============= TYPE ARBRE MODELS =============
class TypeArbreCreate(BaseModel):
    nom_fr: str
    nom_ar: str

class TypeArbre(BaseModel):
    id: int
    nom_fr: str
    nom_ar: str

# ============= TYPE SUPERFICIE MODELS =============
class TypeSuperficieCreate(BaseModel):
    nom_fr: str
    nom_ar: str
    categorie: str

class TypeSuperficie(BaseModel):
    id: int
    nom_fr: str
    nom_ar: str
    categorie: str

# ============= CULTURE MODELS =============
class CultureCreate(BaseModel):
    recensement_id: str
    type_culture_id: int
    surface_sec: Optional[float] = None
    surface_irrigue: Optional[float] = None
    surface_intercalaire: Optional[float] = None

class Culture(BaseModel):
    id: str
    recensement_id: str
    type_culture_id: int
    surface_sec: Optional[float] = None
    surface_irrigue: Optional[float] = None
    surface_intercalaire: Optional[float] = None

# ============= ARBRE MODELS =============
class ArbreCreate(BaseModel):
    recensement_id: str
    type_arbre_id: int
    nombre: int

class Arbre(BaseModel):
    id: str
    recensement_id: str
    type_arbre_id: int
    nombre: int

# ============= SUPERFICIE MODELS =============
class SuperficieCreate(BaseModel):
    recensement_id: str
    type_superficie_id: int
    surface_sec: Optional[float] = None
    surface_irrigue: Optional[float] = None

class Superficie(BaseModel):
    id: str
    recensement_id: str
    type_superficie_id: int
    surface_sec: Optional[float] = None
    surface_irrigue: Optional[float] = None

# ============= ENDPOINTS =============

@app.get("/")
async def root():
    return {"message": "G3 Agriculture Complete API", "status": "working"}

@app.get("/health")
async def health():
    return {"status": "healthy", "models": ["enqueteurs", "recensements", "cultures", "arbres", "superficies", "types"]}

# ============= ENQUÊTEUR ENDPOINTS =============
@app.post("/enqueteurs", response_model=Enqueteur)
async def create_enqueteur(enqueteur: EnqueteurCreate):
    new_enqueteur = Enqueteur(
        id_enqueteur=str(uuid.uuid4()),
        nom=enqueteur.nom,
        prenom=enqueteur.prenom,
        email=enqueteur.email,
        telephone=enqueteur.telephone,
        region=enqueteur.region,
        actif=True,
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
        if enqueteur.id_enqueteur == enqueteur_id:
            return enqueteur
    raise HTTPException(status_code=404, detail="Enquêteur non trouvé")

# ============= RECENSEMENT ENDPOINTS =============
@app.post("/recensements", response_model=Recensement)
async def create_recensement(recensement: RecensementCreate):
    new_recensement = Recensement(
        id_recensement=str(uuid.uuid4()),
        date_recensement=datetime.now().date().isoformat(),
        campagne_agricole=recensement.campagne_agricole,
        id_enqueteur=recensement.id_enqueteur,
        statut=recensement.statut,
        date_debut=recensement.date_debut,
        date_fin=recensement.date_fin,
        observations=recensement.observations,
        created_at=datetime.now().isoformat(),
        updated_at=datetime.now().isoformat()
    )
    recensements.append(new_recensement)
    return new_recensement

@app.get("/recensements", response_model=List[Recensement])
async def get_recensements():
    return recensements

@app.get("/recensements/{recensement_id}", response_model=Recensement)
async def get_recensement(recensement_id: str):
    for recensement in recensements:
        if recensement.id_recensement == recensement_id:
            return recensement
    raise HTTPException(status_code=404, detail="Recensement non trouvé")

# ============= TYPE CULTURE ENDPOINTS =============
@app.post("/type-cultures", response_model=TypeCulture)
async def create_type_culture(type_culture: TypeCultureCreate):
    new_type = TypeCulture(
        id=len(type_cultures) + 1,
        categorie_id=type_culture.categorie_id,
        nom_fr=type_culture.nom_fr,
        nom_ar=type_culture.nom_ar
    )
    type_cultures.append(new_type)
    return new_type

@app.get("/type-cultures", response_model=List[TypeCulture])
async def get_type_cultures():
    return type_cultures

@app.get("/type-cultures/{type_culture_id}", response_model=TypeCulture)
async def get_type_culture(type_culture_id: int):
    for type_culture in type_cultures:
        if type_culture.id == type_culture_id:
            return type_culture
    raise HTTPException(status_code=404, detail="Type culture non trouvé")

# ============= TYPE ARBRE ENDPOINTS =============
@app.post("/type-arbres", response_model=TypeArbre)
async def create_type_arbre(type_arbre: TypeArbreCreate):
    new_type = TypeArbre(
        id=len(type_arbres) + 1,
        nom_fr=type_arbre.nom_fr,
        nom_ar=type_arbre.nom_ar
    )
    type_arbres.append(new_type)
    return new_type

@app.get("/type-arbres", response_model=List[TypeArbre])
async def get_type_arbres():
    return type_arbres

@app.get("/type-arbres/{type_arbre_id}", response_model=TypeArbre)
async def get_type_arbre(type_arbre_id: int):
    for type_arbre in type_arbres:
        if type_arbre.id == type_arbre_id:
            return type_arbre
    raise HTTPException(status_code=404, detail="Type arbre non trouvé")

# ============= TYPE SUPERFICIE ENDPOINTS =============
@app.post("/type-superficies", response_model=TypeSuperficie)
async def create_type_superficie(type_superficie: TypeSuperficieCreate):
    new_type = TypeSuperficie(
        id=len(type_superficies) + 1,
        nom_fr=type_superficie.nom_fr,
        nom_ar=type_superficie.nom_ar,
        categorie=type_superficie.categorie
    )
    type_superficies.append(new_type)
    return new_type

@app.get("/type-superficies", response_model=List[TypeSuperficie])
async def get_type_superficies():
    return type_superficies

@app.get("/type-superficies/{type_superficie_id}", response_model=TypeSuperficie)
async def get_type_superficie(type_superficie_id: int):
    for type_superficie in type_superficies:
        if type_superficie.id == type_superficie_id:
            return type_superficie
    raise HTTPException(status_code=404, detail="Type superficie non trouvé")

# ============= CULTURE ENDPOINTS =============
@app.post("/cultures", response_model=Culture)
async def create_culture(culture: CultureCreate):
    new_culture = Culture(
        id=str(uuid.uuid4()),
        recensement_id=culture.recensement_id,
        type_culture_id=culture.type_culture_id,
        surface_sec=culture.surface_sec,
        surface_irrigue=culture.surface_irrigue,
        surface_intercalaire=culture.surface_intercalaire
    )
    cultures.append(new_culture)
    return new_culture

@app.get("/cultures", response_model=List[Culture])
async def get_cultures():
    return cultures

@app.get("/cultures/{recensement_id}", response_model=List[Culture])
async def get_cultures_by_recensement(recensement_id: str):
    return [c for c in cultures if c.recensement_id == recensement_id]

# ============= ARBRE ENDPOINTS =============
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

@app.get("/arbres/{recensement_id}", response_model=List[Arbre])
async def get_arbres_by_recensement(recensement_id: str):
    return [a for a in arbres if a.recensement_id == recensement_id]

# ============= SUPERFICIE ENDPOINTS =============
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

@app.get("/superficies/{recensement_id}", response_model=List[Superficie])
async def get_superficies_by_recensement(recensement_id: str):
    return [s for s in superficies if s.recensement_id == recensement_id]

# ============= INITIAL DATA =============
@app.post("/init-data")
async def init_data():
    # Add sample type cultures
    sample_cultures = [
        TypeCulture(id=1, categorie_id=1, nom_fr="Blé dur", nom_ar="Durum wheat"),
        TypeCulture(id=2, categorie_id=1, nom_fr="Orge", nom_ar="Shaeer"),
        TypeCulture(id=3, categorie_id=2, nom_fr="Pois chiche", nom_ar="Hummos"),
        TypeCulture(id=4, categorie_id=2, nom_fr="Lentilles", nom_ar="Adas")
    ]
    type_cultures.extend(sample_cultures)
    
    # Add sample type arbres
    sample_arbres = [
        TypeArbre(id=1, nom_fr="Olivier", nom_ar="Zaitoun"),
        TypeArbre(id=2, nom_fr="Figuier", nom_ar="Teen"),
        TypeArbre(id=3, nom_fr="Amandier", nom_ar="Looz"),
        TypeArbre(id=4, nom_fr="Pommier", nom_ar="Tfah")
    ]
    type_arbres.extend(sample_arbres)
    
    # Add sample type superficies
    sample_superficies = [
        TypeSuperficie(id=1, nom_fr="Cultures herbacées", nom_ar="Hasheeyat", categorie="SAU"),
        TypeSuperficie(id=2, nom_fr="Terres en jachère", nom_ar="Aradi bawr", categorie="SAU"),
        TypeSuperficie(id=3, nom_fr="Prairies naturelles", nom_ar="Marahi tabieia", categorie="SAU"),
        TypeSuperficie(id=4, nom_fr="Pacages et parcours", nom_ar="Marahi", categorie="SAT")
    ]
    type_superficies.extend(sample_superficies)
    
    return {"message": "Sample data initialized", "counts": {
        "type_cultures": len(type_cultures),
        "type_arbres": len(type_arbres),
        "type_superficies": len(type_superficies)
    }}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8006)
