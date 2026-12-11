# Exercice 4
import sys
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}


# Exercice 4 : Cette fonction crée un article avec POST.
def creer_article():
    nouvel_article = {
        "title": "Mon titre",
        "body": "Mon contenu",
        "userId": 1,
    }
    reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)
    print(reponse.status_code)
    print(reponse.json().get("id"))
    print("Code 201: la ressource a ete creee (pas 200 car ce n'est pas une simple lecture).")
    print("Header envoye:", reponse.request.headers.get("Content-Type"))
    return reponse.json()


# Exercice 4 : Cette fonction remplace un article avec PUT.
def remplacer_article(article_id):
    donnees = {"id": article_id, "title": "Titre remplace", "body": "Nouveau contenu", "userId": 1}
    reponse = requests.put(f"{BASE_URL}/posts/{article_id}", json=donnees, headers=HEADERS)
    print("PUT:", reponse.status_code)
    print(reponse.json())


# Exercice 4 : Cette fonction modifie seulement le titre avec PATCH.
def modifier_titre(article_id, nouveau_titre):
    reponse = requests.patch(
        f"{BASE_URL}/posts/{article_id}",
        json={"title": nouveau_titre},
        headers=HEADERS,
    )
    print("PATCH:", reponse.status_code)
    print(reponse.json())
    print("Avec PUT, si on envoie seulement le titre, les autres champs peuvent disparaitre.")


# Exercice 4 : Cette fonction supprime un article avec DELETE.
def supprimer_article(article_id):
    reponse = requests.delete(f"{BASE_URL}/posts/{article_id}", headers=HEADERS)
    print("DELETE status:", reponse.status_code)
    print("DELETE body:", reponse.text)


# Exercice 4 : Cette fonction lit un article pour le client en ligne de commande.
def lire_article(article_id):
    reponse = requests.get(f"{BASE_URL}/posts/{article_id}", headers=HEADERS)
    print(reponse.status_code)
    print(reponse.json())


# Exercice 4 : Ce bloc gère les commandes du petit client blog.py.
def main():
    if len(sys.argv) < 2:
        print('Usage: python blog.py lire|creer|modifier|supprimer ...')
        return

    commande = sys.argv[1]

    if commande == "lire" and len(sys.argv) == 3:
        lire_article(int(sys.argv[2]))
    elif commande == "creer" and len(sys.argv) == 4:
        reponse = requests.post(
            f"{BASE_URL}/posts",
            json={"title": sys.argv[2], "body": sys.argv[3], "userId": 1},
            headers=HEADERS,
        )
        print(reponse.status_code)
        print(reponse.json())
    elif commande == "modifier" and len(sys.argv) == 4:
        modifier_titre(int(sys.argv[2]), sys.argv[3])
    elif commande == "supprimer" and len(sys.argv) == 3:
        supprimer_article(int(sys.argv[2]))
    else:
        print("Commande invalide.")
        print('Exemples: lire 5 | creer "Titre" "Contenu" | modifier 5 "Nouveau titre" | supprimer 5')


if __name__ == "__main__":
    # Si le script est execute comme "python ex4.py", on montre les actions de l'exercice.
    if len(sys.argv) == 1:
        creer_article()
        remplacer_article(1)
        modifier_titre(1, "Titre modifie avec PATCH")
        supprimer_article(1)
    else:
        main()
