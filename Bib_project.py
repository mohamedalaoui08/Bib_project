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
print("============= MENU CATEGORIE =============")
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
cursor.close() # qui ferme l'outil qui renvoie les requetes 
connexion.close() # qui ferme la connexion avec mysql 

