# Exercice 3
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


# Exercice 3 : Cette fonction affiche les infos d'un article avec son auteur.
def afficher_article(post_id):
    article = requests.get(f"{BASE_URL}/posts/{post_id}").json()
    auteur = requests.get(f"{BASE_URL}/users/{article['userId']}").json()
    commentaires = requests.get(f"{BASE_URL}/posts/{post_id}/comments").json()
    print(f"Titre   : {article['title']}")
    print(f"Auteur  : {auteur['name']}")
    print(f"Comment.: {len(commentaires)}")


# Exercice 3 : Cette fonction trouve l'utilisateur avec le plus de commentaires reçus.
def utilisateur_plus_commente():
    users = requests.get(f"{BASE_URL}/users").json()
    posts = requests.get(f"{BASE_URL}/posts").json()
    comments = requests.get(f"{BASE_URL}/comments").json()

    posts_par_user = {}
    for post in posts:
        posts_par_user.setdefault(post["userId"], []).append(post["id"])

    commentaires_par_post = {}
    for com in comments:
        pid = com["postId"]
        commentaires_par_post[pid] = commentaires_par_post.get(pid, 0) + 1

    meilleur_user = None
    meilleur_total = -1
    for user in users:
        total = 0
        for post_id in posts_par_user.get(user["id"], []):
            total += commentaires_par_post.get(post_id, 0)
        if total > meilleur_total:
            meilleur_total = total
            meilleur_user = user["name"]

    print(f"Utilisateur le plus commente: {meilleur_user} ({meilleur_total})")


# Exercice 3 : Cette fonction liste les domaines des emails des commentateurs de l'utilisateur 1.
def domaines_commentateurs_user_1():
    posts = requests.get(f"{BASE_URL}/users/1/posts").json()
    domaines = set()
    for post in posts:
        commentaires = requests.get(f"{BASE_URL}/posts/{post['id']}/comments").json()
        for com in commentaires:
            domaine = com["email"].split("@")[1]
            domaines.add(domaine)
    for domaine in sorted(domaines):
        print(domaine)


# Exercice 3 : Cette version optimisée appelle chaque route une seule fois (3 requêtes HTTP).
def domaines_commentateurs_user_1_optimise():
    posts = requests.get(f"{BASE_URL}/posts").json()
    comments = requests.get(f"{BASE_URL}/comments").json()
    users = requests.get(f"{BASE_URL}/users").json()
    # 3 requetes HTTP au total: /posts, /comments, /users (chaque route appelee une seule fois).
    post_ids_user_1 = [p["id"] for p in posts if p["userId"] == 1]
    domaines = set()
    for com in comments:
        if com["postId"] in post_ids_user_1:
            domaines.add(com["email"].split("@")[1])
    for domaine in sorted(domaines):
        print(domaine)
    print("Nombre de requetes HTTP (version optimisee): 3")


if __name__ == "__main__":
    afficher_article(1)
    utilisateur_plus_commente()
    print("Domaines (version simple):")
    # domaines_commentateurs_user_1()  # version non optimisee (11 requetes)
    domaines_commentateurs_user_1_optimise()
