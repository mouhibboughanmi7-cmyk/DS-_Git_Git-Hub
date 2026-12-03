taches = []

def ajouter_tache():
    titre = input("Donner le titre de la tâche : ")

    if titre.strip() == "":
        print("Erreur : titre vide !")
    else:
        numero = len(taches) + 1
        tache = {"numero": numero, "titre": titre, "etat": "À faire"}
        taches.append(tache)
        print("Félicitations! Votre tâche a été ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
    else:
        print("\n===== LISTE DES TACHES =====")
        for tache in taches:
            print(tache["numero"], "-", tache["titre"], "-", tache["etat"])


def rechercher_tache():
    mot_cle = input("Donner un mot-clé : ")
    trouve = False

    for tache in taches:
        if mot_cle.lower() in tache["titre"].lower():
            print(tache["numero"], "-", tache["titre"])
            trouve = True

    if trouve == False:
        print("Aucune tâche trouvée.")


def modifier_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Donner le numéro de la tâche à modifier : "))
    except ValueError:
        print("Erreur : veuillez saisir un numéro valide.")
        return

    for tache in taches:
        if tache["numero"] == numero:
            nouveau_titre = input("Donner le nouveau titre : ")

            if nouveau_titre.strip() != "":
                tache["titre"] = nouveau_titre
                print("Tâche modifiée avec succès.")
            else:
                print("Erreur : titre vide !")
            return

    print("Erreur : numéro de tâche inexistant.")


def supprimer_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Donner le numéro de la tâche à supprimer : "))
    except ValueError:
        print("Erreur : veuillez saisir un numéro valide.")
        return

    for tache in taches:
        if tache["numero"] == numero:
            confirmation = input("Confirmer la suppression ? (oui/non) : ")

            if confirmation.lower() == "oui":
                taches.remove(tache)

                for i in range(len(taches)):
                    taches[i]["numero"] = i + 1

                print("Tâche supprimée avec succès.")
            else:
                print("Suppression annulée.")
            return

    print("Erreur : numéro de tâche inexistant.")


def terminer_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Donner le numéro de la tâche terminée : "))
    except ValueError:
        print("Erreur : veuillez saisir un numéro valide.")
        return

    for tache in taches:
        if tache["numero"] == numero:
            if tache["etat"] == "Terminée":
                print("Cette tâche est déjà terminée.")
            else:
                tache["etat"] = "Terminée"
                print("Félicitations ! Tâche marquée comme terminée.")
            return

    print("Erreur : numéro de tâche inexistant.")


while True:
    print("\n===== MENU PRINCIPAL =====")
    print("1 - Ajouter une tâche")
    print("2 - Afficher les tâches")
    print("3 - Rechercher une tâche")
    print("4 - Modifier une tâche")
    print("5 - Supprimer une tâche")
    print("6 - Marquer comme terminée")
    print("0 - Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        modifier_tache()
    elif choix == "5":
        supprimer_tache()
    elif choix == "6":
        terminer_tache()
    elif choix == "0":
        print("Merci d'avoir utilisé notre application.")
        break
    else:
        print("Erreur : choix invalide.")

