print("Bienvenue dans Bib_project")
                            # connecter mysql avec python
import mysql.connector

try:
    connexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="Simo2005",
        database="Bib_project"
    )

    if connexion.is_connected():
        print("Connexion réussie à la base Bib_project !")

except mysql.connector.Error as erreur:
    print("Erreur de connexion :", erreur)

                            # Première fonctionnalité : consulter le catalogue

cursor = connexion.cursor()

cursor.execute("SELECT * FROM Livre")

livres = cursor.fetchall()

for livre in livres:
    print(livre)

cursor.close()
connexion.close()