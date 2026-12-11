# Exercice 6
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
compteur_requetes = 0


# Exercice 6 : Cette fonction fait un appel API avec timeout et gestion d'erreurs.
def appel_api(url, params=None, tentatives=3, timeout=2):
    global compteur_requetes
    attente = 1
    for essai in range(1, tentatives + 1):
        try:
            compteur_requetes += 1
            reponse = requests.get(url, params=params, timeout=timeout)
            if reponse.status_code == 404:
                print(f"Ressource introuvable: {url}")
                return None
            if 500 <= reponse.status_code < 600:
                print(f"Erreur serveur {reponse.status_code}, essai {essai}/{tentatives}.")
            else:
                reponse.raise_for_status()
                return reponse.json()
        except requests.exceptions.Timeout:
            print(f"Timeout, essai {essai}/{tentatives}.")
        except requests.exceptions.ConnectionError:
            print(f"Connexion impossible, essai {essai}/{tentatives}.")

        if essai < tentatives:
            time.sleep(attente)
            attente *= 2
    return None


# Exercice 6 : Cette fonction récupère une ressource de l'API.
def get_resource(resource):
    return appel_api(f"{BASE_URL}/{resource}")
