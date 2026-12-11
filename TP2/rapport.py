# Exercice 6
import argparse
import csv
import json
import sys

import api


# Exercice 6 : Cette fonction calcule les statistiques pour chaque utilisateur.
def construire_rapport(users, posts, comments, todos, albums):
    posts_par_user = {}
    for post in posts:
        posts_par_user.setdefault(post["userId"], []).append(post["id"])

    commentaires_par_post = {}
    for com in comments:
        pid = com["postId"]
        commentaires_par_post[pid] = commentaires_par_post.get(pid, 0) + 1

    todos_par_user = {}
    for todo in todos:
        todos_par_user.setdefault(todo["userId"], []).append(todo)

    albums_par_user = {}
    for album in albums:
        albums_par_user.setdefault(album["userId"], []).append(album)

    rapport = []
    for user in users:
        user_posts = posts_par_user.get(user["id"], [])
        nb_commentaires = sum(commentaires_par_post.get(pid, 0) for pid in user_posts)
        user_todos = todos_par_user.get(user["id"], [])
        nb_taches = len(user_todos)
        terminees = sum(1 for t in user_todos if t["completed"])
        taux = (terminees / nb_taches * 100) if nb_taches else 0.0
        rapport.append(
            {
                "id": user["id"],
                "nom": user["name"],
                "ville": user["address"]["city"],
                "articles": len(user_posts),
                "commentaires_recus": nb_commentaires,
                "taches": nb_taches,
                "taux_termine": round(taux, 1),
                "albums": len(albums_par_user.get(user["id"], [])),
            }
        )

    rapport.sort(key=lambda x: x["commentaires_recus"], reverse=True)
    return rapport


# Exercice 6 : Cette fonction exporte le rapport en CSV.
def exporter_csv(rapport, nom_fichier):
    champs = ["id", "nom", "ville", "articles", "commentaires_recus", "taches", "taux_termine", "albums"]
    with open(nom_fichier, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=champs)
        writer.writeheader()
        writer.writerows(rapport)


# Exercice 6 : Cette fonction exporte le rapport en JSON.
def exporter_json(rapport, nom_fichier):
    with open(nom_fichier, "w", encoding="utf-8") as fichier:
        json.dump(rapport, fichier, indent=2, ensure_ascii=False)


# Exercice 6 : Cette fonction affiche un résumé du rapport dans le terminal.
def afficher_resume(rapport):
    plus_actif = max(rapport, key=lambda x: x["commentaires_recus"])
    moyenne_taux = sum(u["taux_termine"] for u in rapport) / len(rapport)
    print(f"Utilisateur le plus actif: {plus_actif['nom']} ({plus_actif['commentaires_recus']} commentaires)")
    print(f"Moyenne du taux de taches terminees: {moyenne_taux:.1f}%")
    print(f"Nombre total de requetes HTTP: {api.compteur_requetes}")


# Exercice 6 : Cette fonction lance le mini-projet et gère les options.
def main():
    parser = argparse.ArgumentParser(description="Genere un rapport d'activite JSONPlaceholder.")
    parser.add_argument("--user", type=int, help="Genere le rapport pour un seul utilisateur")
    parser.add_argument("--format", choices=["csv", "json", "both"], default="both", help="Format de sortie")
    args = parser.parse_args()

    users = api.get_resource("users")
    posts = api.get_resource("posts")
    comments = api.get_resource("comments")
    todos = api.get_resource("todos")
    albums = api.get_resource("albums")

    if None in (users, posts, comments, todos, albums):
        print("Erreur: API injoignable ou donnees incompletes. Arret propre du script.")
        sys.exit(1)

    rapport = construire_rapport(users, posts, comments, todos, albums)

    if args.user is not None:
        rapport = [u for u in rapport if u["id"] == args.user]
        if not rapport:
            print(f"Utilisateur {args.user} introuvable.")
            sys.exit(1)

    if args.format in ("csv", "both"):
        exporter_csv(rapport, "rapport.csv")
    if args.format in ("json", "both"):
        exporter_json(rapport, "rapport.json")

    afficher_resume(rapport)


if __name__ == "__main__":
    main()
