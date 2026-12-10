# University API — Étudiants

Projet **API et Web (TP1)** : une API REST de gestion d'étudiants construite avec **FastAPI** au-dessus de l'ORM **Django**, une base **SQLite**, et un notebook **Jupyter/pandas** pour l'analyse et l'export des données.

L'API expose un CRUD complet sur les étudiants, avec validation des données (Pydantic), codes HTTP standards et données persistées dans la base Django.

---

## Sommaire

- [Fonctionnalités](#fonctionnalités)
- [Stack technique](#stack-technique)
- [Structure du projet](#structure-du-projet)
- [Modèle de données](#modèle-de-données)
- [Installation](#installation)
- [Lancement](#lancement)
- [API REST](#api-rest)
- [Exemples d'utilisation](#exemples-dutilisation)
- [Notebook d'analyse](#notebook-danalyse)
- [Collection Postman](#collection-postman)
- [Fichiers générés](#fichiers-générés)

---

## Fonctionnalités

- CRUD complet sur les étudiants (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`).
- Validation stricte des entrées via Pydantic (`extra="forbid"`, longueur du nom, sexe limité à `F`/`M`).
- Mise à jour partielle avec `PATCH` (seuls les champs envoyés sont modifiés).
- Gestion des erreurs : `404` (étudiant introuvable) et `422` (validation / champ interdit ou nul).
- Persistance via l'ORM Django dans une base SQLite.
- Documentation interactive auto-générée par FastAPI (`/docs`).
- Notebook d'analyse : tests de l'API avec `requests`, nettoyage et statistiques avec `pandas`, export CSV/Excel.
- Collection Postman prête à l'emploi.

## Stack technique

| Outil | Version | Rôle |
|-------|---------|------|
| Python | 3.9 | Langage |
| Django | 4.2.30 | ORM, settings, admin |
| FastAPI | 0.128.8 | Framework de l'API REST |
| Uvicorn | 0.39.0 | Serveur ASGI |
| Pydantic | 2.13.5 | Validation des schémas |
| pandas | 2.3.3 | Analyse des données (notebook) |
| openpyxl | 3.1.5 | Export Excel |
| requests | 2.32.5 | Appels HTTP (notebook) |
| SQLite | — | Base de données |

## Structure du projet

```
universityapi/
├── manage.py                      # CLI Django
├── db.sqlite3                     # Base de données SQLite
├── university/                    # Projet Django
│   ├── settings.py                # Configuration (apps, DB, i18n)
│   ├── urls.py                    # Routes Django (admin)
│   ├── asgi.py / wsgi.py
├── students/                      # Application Django
│   ├── models.py                  # Modèle Student
│   ├── admin.py
│   ├── migrations/                # Migration initiale
│   └── ...
├── backend/
│   └── main.py                    # Application FastAPI (endpoints + schémas)
├── analyse_etudiants.ipynb        # Notebook de tests et d'analyse
├── api & web.postman_collection.json
├── etudiants.csv                  # Export CSV du rapport
└── etudiants.xlsx                 # Export Excel (3 feuilles)
```

> **Architecture** : FastAPI est branché sur l'ORM Django. `backend/main.py` configure `DJANGO_SETTINGS_MODULE`, appelle `django.setup()` puis réutilise le modèle `Student` défini dans `students/models.py`. Les deux frameworks partagent donc la même base de données.

## Modèle de données

Modèle `Student` (`students/models.py`) :

| Champ | Type | Contraintes |
|-------|------|-------------|
| `id` | BigAutoField | Clé primaire (auto) |
| `name` | CharField(150) | Requis, 1 à 150 caractères |
| `date_of_birth` | DateField | Optionnel (`null=True`, `blank=True`), format `YYYY-MM-DD` |
| `sexe` | CharField(1) | Requis, valeurs autorisées : `F` (Féminin) ou `M` (Masculin) |

## Installation

```bash
# Créer et activer un environnement virtuel
python3 -m venv .venv
source .venv/bin/activate

# Installer les dépendances
pip install django fastapi uvicorn pydantic pandas openpyxl requests jupyterlab

# Appliquer les migrations (crée/actualise db.sqlite3)
python manage.py migrate
```

## Lancement

L'API est servie par **Uvicorn** sur le port `8000` (celui utilisé par la collection Postman et le notebook) :

```bash
uvicorn backend.main:app --reload --port 8000
```

- API : <http://127.0.0.1:8000>
- Documentation Swagger : <http://127.0.0.1:8000/docs>
- Documentation ReDoc : <http://127.0.0.1:8000/redoc>
- Schéma OpenAPI : <http://127.0.0.1:8000/openapi.json>

L'admin Django peut être lancé séparément (autre port pour éviter le conflit) :

```bash
python manage.py createsuperuser
python manage.py runserver 8001     # admin : http://127.0.0.1:8001/admin/
```

## API REST

Base URL : `http://127.0.0.1:8000`

| Méthode | Endpoint | Description | Succès | Erreurs |
|---------|----------|-------------|--------|---------|
| `GET` | `/` | Message de test | `200` | — |
| `GET` | `/students` | Liste tous les étudiants (triés par `id`) | `200` | — |
| `GET` | `/students/{id}` | Récupère un étudiant | `200` | `404` |
| `POST` | `/students` | Crée un étudiant | `201` | `422` |
| `PUT` | `/students/{id}` | Remplace toutes les données d'un étudiant | `200` | `404`, `422` |
| `PATCH` | `/students/{id}` | Modifie uniquement les champs envoyés | `200` | `404`, `422` |
| `DELETE` | `/students/{id}` | Supprime un étudiant | `204` | `404` |

### Corps de requête

`POST /students` — schéma `StudentCreate` :

```json
{
  "name": "Carole Bernard",
  "date_of_birth": "2002-12-01",
  "sexe": "F"
}
```

- `name` : requis, `1` à `150` caractères.
- `date_of_birth` : optionnel, format `YYYY-MM-DD`.
- `sexe` : requis, `"F"` ou `"M"`.
- Champs supplémentaires **interdits** (`extra="forbid"` → `422`).

`PUT /students/{id}` — remplace les trois champs (même schéma que `StudentCreate`).

`PATCH /students/{id}` — schéma `StudentUpdate`, tous les champs optionnels :

```json
{ "name": "Carole Anne Martin" }
```

> `name` et `sexe` ne peuvent pas être mis à `null` (`422`).

### Format de réponse d'un étudiant

```json
{
  "id": 3,
  "name": "Carole Bernard",
  "date_of_birth": "2002-12-01",
  "sexe": "F"
}
```

## Exemples d'utilisation

```bash
# Message d'accueil
curl http://127.0.0.1:8000/

# Lister les étudiants
curl http://127.0.0.1:8000/students

# Récupérer l'étudiant 3
curl http://127.0.0.1:8000/students/3

# Créer un étudiant
curl -X POST http://127.0.0.1:8000/students \
  -H "Content-Type: application/json" \
  -d '{"name":"Carole Bernard","date_of_birth":"2002-12-01","sexe":"F"}'

# Mise à jour complète
curl -X PUT http://127.0.0.1:8000/students/3 \
  -H "Content-Type: application/json" \
  -d '{"name":"Carole Martin","date_of_birth":"2002-12-01","sexe":"F"}'

# Mise à jour partielle
curl -X PATCH http://127.0.0.1:8000/students/3 \
  -H "Content-Type: application/json" \
  -d '{"name":"Carole Anne Martin"}'

# Supprimer
curl -X DELETE http://127.0.0.1:8000/students/3
```

## Notebook d'analyse

`analyse_etudiants.ipynb` déroule un scénario complet en 3 parties :

1. **Tests de l'API** (`requests`) : `GET`, `POST`, `PUT`, `PATCH` (dont vérification `422`), `DELETE` (vérification `204` puis `404`).
2. **Analyse avec pandas** : création d'un `DataFrame`, nettoyage (noms, dates, codes de sexe), détection d'anomalies, filtres, statistiques par sexe et par année de naissance.
3. **Export** : génération de `etudiants.csv` (séparateur `;`, UTF-8 BOM) et `etudiants.xlsx` (3 feuilles : `Etudiants`, `Effectifs`, `Naissances`).

Prérequis : l'API doit tourner sur `http://127.0.0.1:8000`.

```bash
jupyter lab analyse_etudiants.ipynb
```

## Collection Postman

`api & web.postman_collection.json` contient la collection « api & web » (dossier TP1) couvrant tous les endpoints, avec des tests automatiques (ex. statut `200` et réponse de type liste pour `GET /students`).

Importer le fichier dans Postman puis exécuter les requêtes sur `http://127.0.0.1:8000`.

## Fichiers générés

| Fichier | Description |
|---------|-------------|
| `db.sqlite3` | Base de données SQLite (étudiants) |
| `etudiants.csv` | Rapport des étudiants au format CSV |
| `etudiants.xlsx` | Rapport Excel (étudiants, effectifs par sexe, naissances par année) |

---

Documentation Postman : <https://joint-operations-geoscientist-73300018-s-team.docs.buildwithfern.com/api-web>
