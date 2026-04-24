# G3 Agriculture API - Complete FastAPI Backend

## Description
Complete G3 Agriculture API with FastAPI, featuring all models, endpoints, and pre-populated type data. Compatible with the original database schema.

## Features
- ✅ Complete FastAPI backend
- ✅ All models (Enquêteurs, Recensements, Cultures, Arbres, Superficies)
- ✅ Type endpoints with sample data
- ✅ Interactive Swagger UI documentation
- ✅ In-memory storage (no database required)
- ✅ Ready to share and deploy

## Quick Start

1. Run the API:
```bash
python main_complete.py
```

2. Open in browser:
```
http://localhost:8006/docs
```

## Project Structure

```
g3_simple/
├── main_complete.py          # Main API file
├── API_Documentation.md      # Complete API documentation
├── create_g3_tables.sql      # Database schema reference
└── README.md                 # This file
```

## Installation

1. Créer la base de données avec le SQL original:
```bash
# Exécuter le fichier SQL dans pgAdmin
# Tables: enqueteurs, recensements, exploitation_surfaces
```

2. Installer les dépendances:
```bash
pip install -r requirements.txt
```

3. Lancer l'application:
```bash
cd g3_simple
python main.py
```

## API Endpoints

### Type Endpoints (Pre-populated)
- `GET /type-cultures` - Get all culture types
- `GET /type-arbres` - Get all tree types  
- `GET /type-superficies` - Get all surface types

### Main Models
#### Enquêteurs
- `POST /enqueteurs` - Create new surveyor
- `GET /enqueteurs` - Get all surveyors
- `GET /enqueteurs/{id}` - Get surveyor details

#### Recensements
- `POST /recensements` - Create new survey
- `GET /recensements` - Get all surveys
- `GET /recensements/{id}` - Get survey details

#### Cultures
- `POST /cultures` - Create new culture
- `GET /cultures` - Get all cultures
- `GET /cultures/{id}` - Get culture details

#### Arbres
- `POST /arbres` - Create new tree
- `GET /arbres` - Get all trees
- `GET /arbres/{id}` - Get tree details

#### Superficies
- `POST /superficies` - Create new surface
- `GET /superficies` - Get all surfaces
- `GET /superficies/{id}` - Get surface details

## Base de Données

### Tables Principales
1. **enqueteurs** - Gestion des enquêteurs
2. **recensements** - Gestion des recensements
3. **exploitation_surfaces** - Gestion des surfaces détaillées

### Champs Principaux

#### Enquêteurs
- `id_enqueteur` (UUID) - Clé primaire
- `nom`, `prenom` - Nom et prénom
- `email`, `telephone` - Contact
- `region` - Région
- `actif` - Statut actif

#### Recensements
- `id_recensement` (UUID) - Clé primaire
- `date_recensement` - Date du recensement
- `campagne_agricole` - Campagne
- `id_enqueteur` (UUID) - Référence enquêteur
- `statut` - Statut du recensement

#### Exploitation Surfaces
- `id_exploitation_surface` (UUID) - Clé primaire
- `id_recensement` (UUID) - Référence recensement
- Champs détaillés pour toutes les surfaces:
  - Cultures herbacées (sec/irrigué)
  - Terres au repos (sec/irrigué)
  - Cultures pérennes (sec/irrigué)
  - Prairies naturelles (sec/irrigué)
  - SAU, SAT, ST
  - Arbres et forêts
  - Énergie, bâti, blocs

## Documentation
- Interactive API Documentation: http://localhost:8006/docs
- Health Check: http://localhost:8006/health
- Complete API Guide: API_Documentation.md

## Configuration
- Framework: FastAPI
- Storage: In-memory (no database required)
- Port: 8006
- Host: 0.0.0.0
- Compatible with original database schema

## Sample Data
The API comes pre-populated with sample data for all type endpoints:
- 4 culture types (Blé dur, Orge, Pois chiche, Lentilles)
- 4 tree types (Olivier, Figuier, Amandier, Pommier)
- 4 surface types (Cultures herbacées, Terres en jachère, Prairies naturelles, Pacages et parcours)

## Share & Deploy
Ready to share with friends or deploy to production. Simply send the `main_complete.py` file along with the documentation.
