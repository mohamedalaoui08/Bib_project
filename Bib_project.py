import mysql.connector
from config import DB_CONFIG

print("Bienvenue dans Bib_project")

#  Connecter MySQL avec Python
try:
    connexion = mysql.connector.connect(**DB_CONFIG)

    if connexion.is_connected():
        print("Connexion réussie à la base Bib_project !")

except mysql.connector.Error as erreur:
    print("Erreur de connexion :", erreur)

    # ----------------- Affichage du menu ----------------------
print("========= Gestion de livres ===========")
print("1. Afficher les livres")
print("2. Ajouter un livre")
print("3. Modifier un livre")
print("4. Supprimer un livre")

choix = input("Ton choix (1, 2, 3 ou 4) : ")
cursor = connexion.cursor()
# 1. Afficher les livres
if choix == "1":
    
    cursor.execute("SELECT * FROM livre")
    livres = cursor.fetchall()

    for livre in livres:
        print(livre)


# 2. L'ajout d'un livre 
elif choix == "2":
    titre = input("Titre du livre : ")
    auteur = input("Auteur du livre : ")
    id_categorie = input("ID de la catégorie : ")

    cursor.execute("INSERT INTO Livre (titre, auteur, id_categorie) VALUES (%s, %s, %s)", (titre, auteur, id_categorie))

    connexion.commit()

    print("Livre ajoute !")

# 3. Modifier un livre 
elif choix == "3":
    id_livre = input("ID du livre à modifier : ")
    nouveau_titre = input("Nouveau titre : ")
    nouvel_auteur = input("Nouvel auteur : ")

    if nouveau_titre != "":
        cursor.execute("UPDATE Livre SET titre = %s WHERE id = %s", (nouveau_titre, id_livre))

    if nouvel_auteur != "":
        cursor.execute("UPDATE Livre SET auteur = %s WHERE id = %s", (nouvel_auteur, id_livre))
    connexion.commit()

    print("Livre modifie !")

# 4.Supprimer un livre 
elif choix =="4":
    id_livre = input("ID du livre à supprimer : ")

    cursor.execute("DELETE FROM Livre WHERE id = %s", (id_livre,))
    connexion.commit()

    print("Livre supprime !")
else:
    print("Choix invalide.")


# ---------------- MENU CATEGORIE ------------------
print("============= MENU CATEGORIE ==============")
print("1. Afficher les categories")
print("2. Ajouter une categorie")
print("3. Modifier une categorie")
print("4. Supprimer une categorie")

choix = input("Ton choix (1, 2, 3 ou 4) : ")

if choix == "1":
    cursor.execute("SELECT * FROM categorie")
    categories = cursor.fetchall()
    for cat in categories:
        print(cat)

elif choix == "2":
    titre = input("Titre de la catégorie : ")
    cursor.execute("INSERT INTO categorie (titre) VALUES (%s)", (titre,))
    connexion.commit()
    print("Catégorie ajoutée !")

elif choix == "3":
    id_cat = input("ID de la catégorie à modifier : ")
    nouveau_titre = input("Nouveau titre : ")
    cursor.execute("UPDATE categorie SET titre = %s WHERE id = %s", (nouveau_titre, id_cat))
    connexion.commit()
    print("Catégorie modifiée !")

elif choix == "4":
    id_cat = input("ID de la catégorie à supprimer : ")
    cursor.execute("DELETE FROM categorie WHERE id = %s", (id_cat,))
    connexion.commit()
    print("Catégorie supprimée !")
else:
    print("Choix invalide.")


# --- MENU EMPRUNT ---
print("=== MENU EMPRUNT ===")
print("1. Afficher les emprunts")
print("2. Ajouter un emprunt")
print("3. Modifier un emprunt")
print("4. Supprimer un emprunt")

choix = input("Ton choix (1, 2, 3 ou 4) : ")

if choix == "1":

    cursor.execute("SELECT * FROM Emprunt")
    emprunts = cursor.fetchall()
    for emp in emprunts:
        print(emp)

elif choix == "2":
   
    date_debut = input("Date de début (AAAA-MM-JJ) : ")
    date_fin = input("Date de fin (AAAA-MM-JJ) : ")
    id_adherent = input("ID de l'adherent : ")
    id_livre = input("ID du livre : ")
    cursor.execute(
        "INSERT INTO Emprunt (date_debut, date_fin, id_adherent, id_livre) VALUES (%s, %s, %s, %s)",
        (date_debut, date_fin, id_adherent, id_livre)
    )
    connexion.commit()
    print("Emprunt ajouté !")

elif choix == "3":
    id_emprunt = input("ID de l'emprunt à modifier : ")
    new_debut = input("Nouvelle date de début (AAAA-MM-JJ: ")
    new_fin = input("Nouvelle date de fin (AAAA-MM-JJ, ")
    new_adherent = input("Nouvel ID adhérent  : ")
    new_livre = input("Nouvel ID livre : ")

    if new_debut != "":
        cursor.execute("UPDATE Emprunt SET date_debut = %s WHERE id = %s", (new_debut, id_emprunt))
    if new_fin != "":
        cursor.execute("UPDATE Emprunt SET date_fin = %s WHERE id = %s", (new_fin, id_emprunt))
    if new_adherent != "":
        cursor.execute("UPDATE Emprunt SET id_adherent = %s WHERE id = %s", (new_adherent, id_emprunt))
    if new_livre != "":
        cursor.execute("UPDATE Emprunt SET id_livre = %s WHERE id = %s", (new_livre, id_emprunt))

    connexion.commit()
    print("Emprunt modifié !")
elif choix == "4":
    id_emprunt = input("ID de l'emprunt à supprimer : ")
    cursor.execute("DELETE FROM Emprunt WHERE id = %s", (id_emprunt,))
    connexion.commit()
    print("Emprunt supprimé !")
else:
    print("Choix invalide.")

# --- MENU RÉSERVATION ---
print("=== MENU RÉSERVATION ===")
print("1. Afficher les réservations")
print("2. Ajouter une réservation")
print("3. Modifier une réservation")
print("4. Supprimer une réservation")

choix = input("Ton choix (1, 2, 3 ou 4) : ")

if choix == "1":
    cursor.execute("SELECT * FROM Reservation")
    reservations = cursor.fetchall()
    for res in reservations:
        print(res)

elif choix == "2":
    date_reservation = input("Date de reservation (AAAA-MM-JJ) : ")
    id_adherent = input("ID de l'adherent : ")
    id_livre = input("ID du livre : ")
    cursor.execute(
        "INSERT INTO Reservation (date_reservation, id_adherent, id_livre) VALUES (%s, %s, %s)",
        (date_reservation, id_adherent, id_livre)
    )
    connexion.commit()
    print("Reservation ajoutée !")

elif choix == "3":
    id_res = input("ID de la reservation a modifier : ")
    new_date = input("Nouvelle date (AAAA-MM-JJ) : ")
    new_adherent = input("Nouvel ID adherent : ")
    new_livre = input("Nouvel ID livre : ")

    if new_date != "":
        cursor.execute("UPDATE Reservation SET date_reservation = %s WHERE id = %s", (new_date, id_res))
    if new_adherent != "":
        cursor.execute("UPDATE Reservation SET id_adherent = %s WHERE id = %s", (new_adherent, id_res))
    if new_livre != "":
        cursor.execute("UPDATE Reservation SET id_livre = %s WHERE id = %s", (new_livre, id_res))

    connexion.commit()
    print("Reservation modifiée !")

elif choix == "4":
    id_res = input("ID de la reservation a supprimer : ")
    cursor.execute("DELETE FROM Reservation WHERE id = %s", (id_res,))
    connexion.commit()
    print("Réservation supprimée !")
else:
    print("Choix invalide.")
# --- MENU PÉNALITÉ ---
print("=== MENU PÉNALITÉ ===")
print("1. Afficher les pénalités")
print("2. Ajouter une pénalité")
print("3. Modifier une pénalité")
print("4. Supprimer une pénalité")

choix = input("Ton choix (1, 2, 3 ou 4) : ")

if choix == "1":
    # Afficher une penalite
    cursor.execute("SELECT * FROM Penalite")
    penalites = cursor.fetchall()
    for pen in penalites:
        print(pen)
elif choix == "2":
    # Ajouter une penalite
    montant = input("Montant de la pénalité  : ")
    id_emprunt = input("ID de l'emprunt : ")
    cursor.execute(
        "INSERT INTO Penalite (montant, id_emprunt) VALUES (%s, %s)",
        (montant, id_emprunt)
    )
    connexion.commit()
    print("Pénalité ajoutée !")
elif choix == "3":
    # Modifier une penalite
    id_pen = input("ID de la pénalité à modifier : ")
    new_montant = input("Nouveau montant : ")
    new_statut = input("Nouveau statut ('Payee' ou 'En attente') : ")
    new_emprunt = input("Nouvel ID emprunt  : ")

    if new_montant != "":
        cursor.execute("UPDATE Penalite SET montant = %s WHERE id = %s", (new_montant, id_pen))
    if new_statut != "":
        cursor.execute("UPDATE Penalite SET statut = %s WHERE id = %s", (new_statut, id_pen))
    if new_emprunt != "":
        cursor.execute("UPDATE Penalite SET id_emprunt = %s WHERE id = %s", (new_emprunt, id_pen))

    connexion.commit()
    print("Pénalité modifiée !")
elif choix == "4":
    # Supprimer une penalite
    id_pen = input("ID de la penalite a supprimer : ")
    cursor.execute("DELETE FROM Penalite WHERE id = %s", (id_pen,))
    connexion.commit()
    print("Pénalité supprimée !")
else:
    print("Choix invalide.")

    # --- MENU ADMIN ---
print("=== MENU ADMIN ===")
print("1. Afficher les admins")
print("2. Ajouter un admin")
print("3. Modifier un admin")
print("4. Supprimer un admin")

choix = input("Ton choix (1, 2, 3 ou 4) : ")

if choix == "1":

    cursor.execute("SELECT * FROM Admin")
    admins = cursor.fetchall()
    for admin in admins:
        print(admin)
elif choix == "2":
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    date_naissance = input("Date de naissance (AAAA-MM-JJ) : ")
    email = input("Email : ")
    motdepasse = input("Mot de passe : ")
    # puisque mysql n'accepte pas entre pour la variable de type date
    if date_naissance == "":
        date_naissance = None

    cursor.execute(
        "INSERT INTO Admin (nom, prenom, date_naissance, email, motdepasse) VALUES (%s, %s, %s, %s, %s)",
        (nom, prenom, date_naissance, email, motdepasse)
    )
    connexion.commit()
    print("Admin ajouté !")

elif choix == "3":
    # Modifier admin
    id_admin = input("ID de l'admin à modifier : ")
    new_nom = input("Nouveau nom (Entrée pour ne pas changer) : ")
    new_prenom = input("Nouveau prénom (Entrée pour ne pas changer) : ")
    new_date = input("Nouvelle date de naissance (AAAA-MM-JJ, Entrée pour ne pas changer) : ")
    new_email = input("Nouvel email (Entrée pour ne pas changer) : ")
    new_mdp = input("Nouveau mot de passe (Entrée pour ne pas changer) : ")

    if new_nom != "":
        cursor.execute("UPDATE Admin SET nom = %s WHERE id = %s", (new_nom, id_admin))
    if new_prenom != "":
        cursor.execute("UPDATE Admin SET prenom = %s WHERE id = %s", (new_prenom, id_admin))
    if new_date != "":
        cursor.execute("UPDATE Admin SET date_naissance = %s WHERE id = %s", (new_date, id_admin))
    if new_email != "":
        cursor.execute("UPDATE Admin SET email = %s WHERE id = %s", (new_email, id_admin))
    if new_mdp != "":
        cursor.execute("UPDATE Admin SET motdepasse = %s WHERE id = %s", (new_mdp, id_admin))

    connexion.commit()
    print("Admin modifié !")

elif choix == "4":
    # DELETE (Supprimer)
    id_admin = input("ID de l'admin à supprimer : ")
    cursor.execute("DELETE FROM Admin WHERE id = %s", (id_admin,))
    connexion.commit()
    print("Admin supprimé !")


else:
    print("Choix invalide.")
cursor.close() # qui ferme l'outil qui renvoie les requetes 
connexion.close() # qui ferme la connexion avec mysql 

