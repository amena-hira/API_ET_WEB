# Exercice 2
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


# Exercice 2 : Cette fonction montre l'URL finale avec les paramètres.
def afficher_url_avec_params():
    reponse = requests.get(
        f"{BASE_URL}/todos",
        params={"userId": 3, "completed": "true"},
    )
    print(reponse.url)


# Exercice 2 : Cette fonction compte les tâches terminées et non terminées.
def compter_taches_user_5():
    reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 5})
    taches = reponse.json()
    terminees = sum(1 for t in taches if t["completed"])
    non_terminees = len(taches) - terminees
    print(f"Taches terminees: {terminees}")
    print(f"Taches non terminees: {non_terminees}")


# Exercice 2 : Cette fonction calcule le pourcentage avec une requête par utilisateur.
def pourcentage_par_utilisateur_methode_a():
    resultats = {}
    for user_id in range(1, 11):
        reponse = requests.get(f"{BASE_URL}/todos", params={"userId": user_id})
        taches = reponse.json()
        terminees = sum(1 for t in taches if t["completed"])
        total = len(taches)
        pourcentage = (terminees / total * 100) if total else 0
        resultats[user_id] = pourcentage
    return resultats


# Exercice 2 : Cette fonction calcule le pourcentage avec une seule requête.
def pourcentage_par_utilisateur_methode_b():
    reponse = requests.get(f"{BASE_URL}/todos")
    taches = reponse.json()
    compteur = {user_id: {"total": 0, "terminees": 0} for user_id in range(1, 11)}
    for tache in taches:
        uid = tache["userId"]
        if uid in compteur:
            compteur[uid]["total"] += 1
            if tache["completed"]:
                compteur[uid]["terminees"] += 1
    resultats = {}
    for uid, data in compteur.items():
        total = data["total"]
        terminees = data["terminees"]
        resultats[uid] = (terminees / total * 100) if total else 0
    return resultats


# Exercice 2 : Cette fonction compare le temps des deux méthodes.
def comparer_temps():
    debut = time.time()
    res_a = pourcentage_par_utilisateur_methode_a()
    temps_a = time.time() - debut

    debut = time.time()
    res_b = pourcentage_par_utilisateur_methode_b()
    temps_b = time.time() - debut

    for user_id in range(1, 11):
        print(f"User {user_id}: A={res_a[user_id]:.1f}% B={res_b[user_id]:.1f}%")
    print(f"Temps methode A (10 appels): {temps_a:.3f} s")
    print(f"Temps methode B (1 appel): {temps_b:.3f} s")
    print(
        "Explication: La methode A est plus lente car elle fait 10 requetes HTTP. "
        "La methode B est plus rapide car elle fait une seule requete et calcule en local."
    )


# Exercice 2 : Cette fonction affiche les articles 11 à 20 avec pagination.
def afficher_articles_page_2():
    reponse = requests.get(f"{BASE_URL}/posts", params={"_limit": 10, "_page": 2})
    articles = reponse.json()
    for article in articles:
        print(f"[{article['id']}] {article['title']}")


if __name__ == "__main__":
    afficher_url_avec_params()
    compter_taches_user_5()
    comparer_temps()
    afficher_articles_page_2()
