import mysql.connector
from config import DB_CONFIG

print("Bienvenue dans Bib_project")

# 1. Connecter MySQL avec Python
try:
    connexion = mysql.connector.connect(**DB_CONFIG)

    if connexion.is_connected():
        print("Connexion réussie à la base Bib_project !")

except mysql.connector.Error as erreur:
    print("Erreur de connexion :", erreur)

# 2. Premiere fonctionnalite : consulter le catalogue
cursor = connexion.cursor()
cursor.execute("SELECT * FROM livre")
livres = cursor.fetchall()

for livre in livres:
    print(livre)

cursor.close()
connexion.close()