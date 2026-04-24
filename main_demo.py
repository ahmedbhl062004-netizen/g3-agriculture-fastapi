"""
Demo version of G3 API - Works without database connection
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any
from datetime import datetime
import uuid

app = FastAPI(
    title="Système G3 Agriculture Demo",
    description="Système de gestion agricole demo - Works without database",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage
enqueteurs_db = []
recensements_db = []
exploitation_surfaces_db = []

@app.get("/")
async def root():
    return {"message": "API Système G3 Agriculture Demo", "version": "1.0.0"}

@app.get("/health")
async def health():
    return {"status": "healthy", "database": "in-memory demo"}

# Enquêteur endpoints
@app.post("/enqueteurs")
async def create_enqueteur(enqueteur: dict):
    new_enqueteur = {
        "id_enqueteur": str(uuid.uuid4()),
        "nom": enqueteur.get("nom", ""),
        "prenom": enqueteur.get("prenom", ""),
        "email": enqueteur.get("email", ""),
        "telephone": enqueteur.get("telephone", ""),
        "region": enqueteur.get("region", ""),
        "actif": True,
        "created_at": datetime.utcnow().isoformat()
    }
    enqueteurs_db.append(new_enqueteur)
    return new_enqueteur

@app.get("/enqueteurs")
async def get_enqueteurs():
    return enqueteurs_db

@app.get("/enqueteurs/{enqueteur_id}")
async def get_enqueteur(enqueteur_id: str):
    for enqueteur in enqueteurs_db:
        if enqueteur["id_enqueteur"] == enqueteur_id:
            return enqueteur
    return {"error": "Enquêteur non trouvé"}

# Recensement endpoints
@app.post("/recensements")
async def create_recensement(recensement: dict):
    new_recensement = {
        "id_recensement": str(uuid.uuid4()),
        "date_recensement": datetime.utcnow().date().isoformat(),
        "campagne_agricole": recensement.get("campagne_agricole", ""),
        "id_enqueteur": recensement.get("id_enqueteur", ""),
        "statut": recensement.get("statut", "en_cours"),
        "date_debut": recensement.get("date_debut"),
        "date_fin": recensement.get("date_fin"),
        "observations": recensement.get("observations", ""),
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat()
    }
    recensements_db.append(new_recensement)
    return new_recensement

@app.get("/recensements")
async def get_recensements():
    return recensements_db

@app.get("/recensements/{recensement_id}")
async def get_recensement(recensement_id: str):
    for recensement in recensements_db:
        if recensement["id_recensement"] == recensement_id:
            return recensement
    return {"error": "Recensement non trouvé"}

# Exploitation Surface endpoints
@app.post("/exploitation-surfaces")
async def create_exploitation_surface(exploitation_surface: dict):
    new_surface = {
        "id_exploitation_surface": str(uuid.uuid4()),
        "id_recensement": exploitation_surface.get("id_recensement", ""),
        "cultures_herbacees_sec_hectare": exploitation_surface.get("cultures_herbacees_sec_hectare"),
        "cultures_herbacees_sec_are": exploitation_surface.get("cultures_herbacees_sec_are"),
        "cultures_herbacees_irrig_hectare": exploitation_surface.get("cultures_herbacees_irrig_hectare"),
        "cultures_herbacees_irrig_are": exploitation_surface.get("cultures_herbacees_irrig_are"),
        "created_at": datetime.utcnow().isoformat()
    }
    exploitation_surfaces_db.append(new_surface)
    return new_surface

@app.get("/exploitation-surfaces")
async def get_exploitation_surfaces():
    return exploitation_surfaces_db

@app.get("/exploitation-surfaces/{recensement_id}")
async def get_exploitation_surfaces_by_recensement(recensement_id: str):
    return [s for s in exploitation_surfaces_db if s["id_recensement"] == recensement_id]

# Demo endpoints for other models
@app.post("/cultures")
async def create_culture(culture: dict):
    return {"message": "Culture endpoint - Demo mode", "data": culture}

@app.get("/cultures")
async def get_cultures():
    return [{"message": "Cultures list - Demo mode"}]

@app.post("/arbres")
async def create_arbre(arbre: dict):
    return {"message": "Arbre endpoint - Demo mode", "data": arbre}

@app.get("/arbres")
async def get_arbres():
    return [{"message": "Arbres list - Demo mode"}]

@app.post("/superficies")
async def create_superficie(superficie: dict):
    return {"message": "Superficie endpoint - Demo mode", "data": superficie}

@app.get("/superficies")
async def get_superficies():
    return [{"message": "Superficies list - Demo mode"}]

# Type endpoints
@app.post("/type-cultures")
async def create_type_culture(type_culture: dict):
    return {"message": "Type Culture endpoint - Demo mode", "data": type_culture}

@app.get("/type-cultures")
async def get_type_cultures():
    return [{"message": "Type Cultures list - Demo mode"}]

@app.post("/type-arbres")
async def create_type_arbre(type_arbre: dict):
    return {"message": "Type Arbre endpoint - Demo mode", "data": type_arbre}

@app.get("/type-arbres")
async def get_type_arbres():
    return [{"message": "Type Arbres list - Demo mode"}]

@app.post("/type-superficies")
async def create_type_superficie(type_superficie: dict):
    return {"message": "Type Superficie endpoint - Demo mode", "data": type_superficie}

@app.get("/type-superficies")
async def get_type_superficies():
    return [{"message": "Type Superficies list - Demo mode"}]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
