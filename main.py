"""
Main application for G3 Simple System
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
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
    db_enqueteur = Enqueteur(
        id_enqueteur=uuid.uuid4(),
        **enqueteur.dict(),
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
        **recensement.dict()
    )
    db.add(db_recensement)
    db.commit()
    db.refresh(db_recensement)
    return db_recensement

@app.get("/recensements", response_model=List[Recensement])
async def get_recensements(db: Session = Depends(get_db)):
    return db.query(Recensement).all()

@app.get("/recensements/{recensement_id}", response_model=Recensement)
async def get_recensement(recensement_id: str, db: Session = Depends(get_db)):
    import uuid
    recensement = db.query(Recensement).filter(Recensement.id_recensement == uuid.UUID(recensement_id)).first()
    if not recensement:
        raise HTTPException(status_code=404, detail="Recensement non trouvé")
    return recensement

# Exploitation Surface endpoints
@app.post("/exploitation-surfaces", response_model=ExploitationSurface)
async def create_exploitation_surface(exploitation_surface: ExploitationSurfaceCreate, db: Session = Depends(get_db)):
    import uuid
    db_exploitation_surface = ExploitationSurface(
        id_exploitation_surface=uuid.uuid4(),
        **exploitation_surface.dict()
    )
    db.add(db_exploitation_surface)
    db.commit()
    db.refresh(db_exploitation_surface)
    return db_exploitation_surface

@app.get("/exploitation-surfaces", response_model=List[ExploitationSurface])
async def get_exploitation_surfaces(db: Session = Depends(get_db)):
    return db.query(ExploitationSurface).all()

@app.get("/exploitation-surfaces/{recensement_id}", response_model=List[ExploitationSurface])
async def get_exploitation_surfaces_by_recensement(recensement_id: str, db: Session = Depends(get_db)):
    import uuid
    return db.query(ExploitationSurface).filter(ExploitationSurface.id_recensement == uuid.UUID(recensement_id)).all()

# Culture endpoints
@app.post("/cultures", response_model=Culture)
async def create_culture(culture: CultureCreate, db: Session = Depends(get_db)):
    import uuid
    db_culture = Culture(
        id=uuid.uuid4(),
        **culture.dict()
    )
    db.add(db_culture)
    db.commit()
    db.refresh(db_culture)
    return db_culture

@app.get("/cultures", response_model=List[Culture])
async def get_cultures(db: Session = Depends(get_db)):
    return db.query(Culture).all()

@app.get("/cultures/{recensement_id}", response_model=List[Culture])
async def get_cultures_by_recensement(recensement_id: str, db: Session = Depends(get_db)):
    import uuid
    return db.query(Culture).filter(Culture.recensement_id == uuid.UUID(recensement_id)).all()

# Arbre endpoints
@app.post("/arbres", response_model=Arbre)
async def create_arbre(arbre: ArbreCreate, db: Session = Depends(get_db)):
    import uuid
    db_arbre = Arbre(
        id=uuid.uuid4(),
        **arbre.dict()
    )
    db.add(db_arbre)
    db.commit()
    db.refresh(db_arbre)
    return db_arbre

@app.get("/arbres", response_model=List[Arbre])
async def get_arbres(db: Session = Depends(get_db)):
    return db.query(Arbre).all()

@app.get("/arbres/{recensement_id}", response_model=List[Arbre])
async def get_arbres_by_recensement(recensement_id: str, db: Session = Depends(get_db)):
    import uuid
    return db.query(Arbre).filter(Arbre.recensement_id == uuid.UUID(recensement_id)).all()

# Superficie endpoints
@app.post("/superficies", response_model=Superficie)
async def create_superficie(superficie: SuperficieCreate, db: Session = Depends(get_db)):
    import uuid
    db_superficie = Superficie(
        id=uuid.uuid4(),
        **superficie.dict()
    )
    db.add(db_superficie)
    db.commit()
    db.refresh(db_superficie)
    return db_superficie

@app.get("/superficies", response_model=List[Superficie])
async def get_superficies(db: Session = Depends(get_db)):
    return db.query(Superficie).all()

@app.get("/superficies/{recensement_id}", response_model=List[Superficie])
async def get_superficies_by_recensement(recensement_id: str, db: Session = Depends(get_db)):
    import uuid
    return db.query(Superficie).filter(Superficie.recensement_id == uuid.UUID(recensement_id)).all()

# Type endpoints
@app.post("/type-cultures", response_model=TypeCulture)
async def create_type_culture(type_culture: TypeCultureCreate, db: Session = Depends(get_db)):
    db_type_culture = TypeCulture(**type_culture.dict())
    db.add(db_type_culture)
    db.commit()
    db.refresh(db_type_culture)
    return db_type_culture

@app.get("/type-cultures", response_model=List[TypeCulture])
async def get_type_cultures(db: Session = Depends(get_db)):
    return db.query(TypeCulture).all()

@app.post("/type-arbres", response_model=TypeArbre)
async def create_type_arbre(type_arbre: TypeArbreCreate, db: Session = Depends(get_db)):
    db_type_arbre = TypeArbre(**type_arbre.dict())
    db.add(db_type_arbre)
    db.commit()
    db.refresh(db_type_arbre)
    return db_type_arbre

@app.get("/type-arbres", response_model=List[TypeArbre])
async def get_type_arbres(db: Session = Depends(get_db)):
    return db.query(TypeArbre).all()

@app.post("/type-superficies", response_model=TypeSuperficie)
async def create_type_superficie(type_superficie: TypeSuperficieCreate, db: Session = Depends(get_db)):
    db_type_superficie = TypeSuperficie(**type_superficie.dict())
    db.add(db_type_superficie)
    db.commit()
    db.refresh(db_type_superficie)
    return db_type_superficie

@app.get("/type-superficies", response_model=List[TypeSuperficie])
async def get_type_superficies(db: Session = Depends(get_db)):
    return db.query(TypeSuperficie).all()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
