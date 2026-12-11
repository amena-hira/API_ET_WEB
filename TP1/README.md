# TP - Utilisation de l'API TMDB avec Postman

## Présentation

Dans ce TP, j'utilise l'API TMDB (The Movie Database)
avec Postman pour chercher des films et des acteurs.

L'objectif est de comprendre le fonctionnement d'une API
REST et d'utiliser des requêtes HTTP GET.

## Outils utilisés

- Postman
- API TMDB
- JSON
- JavaScript
- Git et GitHub

## Configuration

1. Créer un compte sur TMDB.
2. Récupérer une clé API.
3. Importer la collection JSON dans Postman.
4. Configurer les variables de la collection :
   - `base_url` : https://api.themoviedb.org/3
   - `api_key` : votre clé API TMDB
5. Envoyer les requêtes.

## Les exercices

| Exercice | Description |
|---|---|
| 1.1 | Rechercher un film par son titre |
| 1.2 | Rechercher des films avec plusieurs filtres |
| 2 | Obtenir les détails d'un film |
| 3 | Rechercher un acteur par son nom |
| 4 | Obtenir la filmographie d'un acteur |
| 5 | Rechercher les 30 films populaires |
| 6 | Comparer les notes de plusieurs films |
| 7 | Créer et publier la documentation Postman |

## Les endpoints utilisés

| Méthode | Endpoint |
|---|---|
| GET | `/search/movie` |
| GET | `/discover/movie` |
| GET | `/movie/{movie_id}` |
| GET | `/search/person` |
| GET | `/person/{person_id}/movie_credits` |
| GET | `/movie/popular` |

## Résultat de l'exercice 6

J'ai choisi Leonardo DiCaprio et j'ai comparé les notes
de huit de ses films avec un script JavaScript dans Postman.

J'utilise la valeur `vote_average` pour comparer les notes.

### Top 3 des films

| Position | Film | Note TMDB |
|---|---|---|
| 1 | Inception | 8,373/10 |
| 2 | Shutter Island | 8,194/10 |
| 3 | Django Unchained | 8,194/10 |

Inception a la meilleure note.
Shutter Island et Django Unchained ont la même note.

## Documentation Postman

[Voir la documentation Postman]()
J'ai créé la documentation de ma collection avec Postman.
Cependant, je ne peux pas la publier car la limite de
publication de Postman est atteinte.

La documentation est disponible dans la collection Postman
au format JSON.

## Sécurité

La clé API est privée.
Elle ne doit pas être publiée sur GitHub.

## Conclusion

Grâce à ce TP, j'ai appris à utiliser une API REST,
à envoyer des requêtes GET, à lire les réponses JSON
et à utiliser des variables dans Postman.

J'ai aussi appris à comparer les résultats et à créer
une documentation API avec Postman.