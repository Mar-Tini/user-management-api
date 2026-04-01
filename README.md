# FastAPI User API

API REST simple pour la gestion des utilisateurs, construite avec FastAPI et une architecture modulaire (routes, services, models, schemas).

---

## Objectif

API CRUD Users propre, modulaire et sécurisée avec authentification JWT      .

---

### Authentification (JWT)

- L’utilisateur envoie : **username + password**
 - Le backend vérifie les identifiants
 - Si OK,  génération d’un JWT access token
 - Le token est utilisé pour accéder aux routes protégées


--- 
## Structure du projet

- app/
    - core/ # Security (JWT, hash password)
    - models/ # Table User (SQLAlchemy)
    - schemas/ # Validation des données (Pydantic)
    - services/ # Logique métier (CRUD User)
    - routes/ # Endpoints API User
    - database/ # Configuration DB
    - main.py

---
## Endpoints principaux

- GET /users  : liste des users
- GET /users/{id} : user par id
- POST /users : créer user
- PUT /users/{id} : modifier user
- DELETE /users/{id} : supprimer user

--- 

## Utilisation Docker

 - Lancer le projet avec Docker

        docker compose up --build -d
 - Arrêter

        docker compose down