# Exercice 1
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


# Exercice 1 : Cette fonction récupère les données d'un utilisateur.
def get_user(user_id):
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()


# Exercice 1 : Ce code montre le type de la réponse JSON.
def afficher_type_reponse():
    reponse = requests.get(f"{BASE_URL}/users/1")
    print(type(reponse.json()))


# Exercice 1 : Cette fonction affiche le nom, l'email et la ville d'un utilisateur.
def afficher_infos_user_1():
    user = get_user(1)
    print(user["name"])
    print(user["email"])
    print(user["address"]["city"])


# Exercice 1 : Cette fonction affiche la liste des utilisateurs.
def afficher_tous_les_utilisateurs():
    reponse = requests.get(f"{BASE_URL}/users")
    utilisateurs = reponse.json()
    for user in utilisateurs:
        print(f"[{user['id']}] {user['name']} - {user['company']['name']}")


if __name__ == "__main__":
    afficher_type_reponse()
    afficher_infos_user_1()
    afficher_tous_les_utilisateurs()
