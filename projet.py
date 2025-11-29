# Mini-gestionnaire de notes (Console)


# Ici on crée une liste vide pour stocker les notes
notes = []

# Fonction 1 : Ajouter une note
def ajouter_note():
    try:
        # On demande une note à l'utilisateur
        note = float(input("Entrez une note (0-20) : "))
        # Vérifie que la note est bien entre 0 et 20 (contrainte du TP)
        if 0 <= note <= 20:
            notes.append(note)  # On ajoute la note dans la liste
            print("Note ajoutée ✅")
        else:
            print("La note doit être entre 0 et 20 ❌")  # Empêche les notes hors limite
    except ValueError:
        # Si l'utilisateur tape autre chose qu'un nombre
        print("Veuillez entrer un nombre valide ❌")  # Gestion des erreurs de saisie

# Fonction 2 : Afficher toutes les notes
def afficher_notes():
    if not notes:  # Vérifie si la liste est vide
        print("Aucune note enregistrée ⚠")
    else:
        print("\n--- Liste des notes ---")
        # enumerate donne l'index (position) et la valeur
        for i, n in enumerate(notes):
            print(f"Index {i} : {n}")

# Fonction 3 : Modifier une note
def modifier_note():
    try:
        # On demande l'index de la note à modifier
        index = int(input("Entrez l'index de la note à modifier : "))
        if 0 <= index < len(notes):  # Vérifie que l'index existe
            nouvelle_note = float(input("Nouvelle note (0-20) : "))
            if 0 <= nouvelle_note <= 20:  # Vérifie la contrainte 0-20
                notes[index] = nouvelle_note  # On remplace la note
                print("Note modifiée ✅")
            else:
                print("La note doit être entre 0 et 20 ❌")
        else:
            print("Index invalide ❌")
    except ValueError:
        print("Veuillez entrer un nombre valide ❌")

# Fonction 4 : Supprimer une note
def supprimer_note():
    try:
        # On demande l'index de la note à supprimer
        index = int(input("Entrez l'index de la note à supprimer : "))
        if 0 <= index < len(notes):  # Vérifie que l'index existe
            notes.pop(index)  # pop enlève la note à cet index
            print("Note supprimée 🗑")
        else:
            print("Index invalide ❌")
    except ValueError:
        print("Veuillez entrer un nombre valide ❌")

# Fonction 5 : Calculer la moyenne
def calculer_moyenne():
    if not notes:  # Empêche la moyenne si la liste est vide (contrainte du TP)
        print("Impossible de calculer la moyenne, aucune note ⚠")
    else:
        moyenne = sum(notes) / len(notes)  # somme / nombre de notes
        print(f"Moyenne : {moyenne:.2f}")  # .2f = 2 chiffres après la virgule

# Fonction 6 : Afficher la note min et max
def note_min_max():
    if not notes:  # Vérifie si la liste est vide
        print("Aucune note enregistrée ⚠")
    else:
        print(f"Note la plus basse : {min(notes)}")
        print(f"Note la plus haute : {max(notes)}")

# Fonction : Afficher le menu
def afficher_menu():
    print("\n=== Gestion des Notes ===")
    print("1 - Ajouter une note")
    print("2 - Afficher les notes")
    print("3 - Modifier une note")
    print("4 - Supprimer une note")
    print("5 - Calculer la moyenne")
    print("6 - Note min / Note max")
    print("7 - Quitter")

# Boucle principale : le programme tourne tant qu'on ne choisit pas Quitter
while True:
    afficher_menu()  # On montre le menu
    choix = input("Votre choix : ")  # On attend la réponse

    # Selon le choix, on appelle la bonne fonction
    if choix == "1":
        ajouter_note()
    elif choix == "2":
        afficher_notes()
    elif choix == "3":
        modifier_note()
    elif choix == "4":
        supprimer_note()
    elif choix == "5":
        calculer_moyenne()
    elif choix == "6":
        note_min_max()
    elif choix == "7":
        print("Fin du programme 👋")
        break  # On sort de la boucle et le programme s'arrête
    else:
        print("Choix invalide ❌")
