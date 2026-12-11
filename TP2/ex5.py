# Exercice 5
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


# Exercice 5 : Cette fonction montre la réponse quand un utilisateur n'existe pas.
def tester_utilisateur_inexistant():
    reponse = requests.get(f"{BASE_URL}/users/999", timeout=2)
    print("Code retour:", reponse.status_code)
    print("Contenu JSON:", reponse.json())


# Exercice 5 : Cette fonction récupère un utilisateur et gère les erreurs HTTP.
def get_user(user_id):
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=2)
        reponse.raise_for_status()
        return reponse.json()
    except requests.exceptions.HTTPError:
        print(f"Utilisateur {user_id} introuvable (erreur HTTP).")
        return None
    except requests.exceptions.Timeout:
        print("La requete a pris trop de temps.")
        return None
    except requests.exceptions.ConnectionError:
        print("Impossible de se connecter au serveur.")
        return None


# Exercice 5 : Cette fonction simule une panne réseau avec une mauvaise adresse.
def tester_panne_reseau():
    try:
        requests.get("https://jsonplaceholder.invalid", timeout=2)
    except requests.exceptions.ConnectionError:
        print("Erreur reseau: serveur injoignable.")


# Exercice 5 : Cette fonction montre la gestion du timeout.
def tester_timeout():
    try:
        requests.get("https://jsonplaceholder.typicode.com/users", timeout=0.001)
    except requests.exceptions.Timeout:
        print("Erreur: la reponse est trop lente (timeout).")


# Exercice 5 : Cette fonction appelle l'API avec plusieurs essais en cas de problème.
def appel_api(url, tentatives=3):
    attente = 1
    for essai in range(1, tentatives + 1):
        try:
            reponse = requests.get(url, timeout=2)
            if reponse.status_code == 404:
                print("Ressource introuvable (404), pas de nouvel essai.")
                return reponse
            if 500 <= reponse.status_code < 600:
                print(f"Erreur serveur {reponse.status_code}, essai {essai}/{tentatives}.")
            else:
                reponse.raise_for_status()
                return reponse
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as erreur:
            print(f"Erreur reseau ({erreur.__class__.__name__}), essai {essai}/{tentatives}.")

        if essai < tentatives:
            time.sleep(attente)
            attente *= 2
    print("Echec: impossible d'obtenir une reponse valide.")
    return None


# Exercice 5 : Tableau demande dans le TP.
# Situation                  | Exception ou code                  | Reaction du script
# Ressource introuvable      | HTTPError / 404                    | Afficher un message clair et renvoyer None
# Serveur injoignable        | requests.exceptions.ConnectionError | Afficher une erreur reseau
# Reponse trop lente         | requests.exceptions.Timeout        | Afficher un message de timeout
# Erreur serveur             | Code 5xx                           | Reessayer avec attente 1s, 2s, 4s


if __name__ == "__main__":
    tester_utilisateur_inexistant()
    print(get_user(999))
    tester_panne_reseau()
    tester_timeout()
    reponse = appel_api(f"{BASE_URL}/users/1")
    if reponse is not None:
        print("appel_api OK:", reponse.status_code)
