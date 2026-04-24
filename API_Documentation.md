# G3 Agriculture API Documentation

## Base URL
```
http://localhost:8006
```

## Interactive Documentation
```
http://localhost:8006/docs
```

## Endpoints

### Type Endpoints
- `GET /type-cultures` - Get all culture types
- `GET /type-arbres` - Get all tree types  
- `GET /type-superficies` - Get all surface types

### Model Endpoints
- `GET /enqueteurs` - Get all surveyors
- `POST /enqueteurs` - Create new surveyor
- `GET /recensements` - Get all surveys
- `POST /recensements` - Create new survey
- `GET /cultures` - Get all cultures
- `POST /cultures` - Create new culture
- `GET /arbres` - Get all trees
- `POST /arbres` - Create new tree
- `GET /superficies` - Get all surfaces
- `POST /superficies` - Create new surface

## Sample Data
The API is pre-populated with sample data for all type endpoints.

## How to Run
```bash
cd C:\Users\ISSER TECH\Desktop\g3_simple
python main_complete.py
```

## Port
The API runs on port 8006.
