use Bib_project;
# Creation des vues 

#Avoir chaque livre avec le nom de sa categorie
CREATE VIEW vue_catalogue AS
SELECT Livre.id, Livre.titre, Livre.auteur,
       Categorie.titre AS categorie
FROM Livre
JOIN Categorie
ON Livre.id_categorie = Categorie.id;
SELECT * FROM vue_catalogue;

#Avoir directement le nom de ladherent et le titre du livre emprunte

CREATE VIEW vue_emprunts AS
SELECT Emprunt.id, Adherent.nom, Adherent.prenom,
       Livre.titre, Emprunt.date_debut, Emprunt.date_fin
FROM Emprunt
JOIN Adherent ON Emprunt.id_adherent = Adherent.id
JOIN Livre ON Emprunt.id_livre = Livre.id;
SELECT * FROM vue_emprunts;

#Avoir ladherent et le livre a reserve

CREATE VIEW vue_reservations AS
SELECT Reservation.id, Adherent.nom, Adherent.prenom,
       Livre.titre, Reservation.date_reservation
FROM Reservation
JOIN Adherent ON Reservation.id_adherent = Adherent.id
JOIN Livre ON Reservation.id_livre = Livre.id;
SELECT * FROM vue_reservations;

#Avoir la penalite avec le nom et le prenom de ladherent concerne

CREATE VIEW vue_penalites AS
SELECT Penalite.id, Adherent.nom, Adherent.prenom,
       Penalite.montant, Penalite.statut
FROM Penalite
JOIN Emprunt ON Penalite.id_emprunt = Emprunt.id
JOIN Adherent ON Emprunt.id_adherent = Adherent.id;
SELECT * FROM vue_penalites;

#Vue contenant les informations des emprunts
CREATE OR REPLACE VIEW vue_emprunts AS
SELECT Emprunt.id,
       Adherent.nom,
       Adherent.prenom,
       Livre.titre,
       Emprunt.date_debut,
       Emprunt.date_fin,
       Emprunt.id_adherent,
       Emprunt.statut
FROM Emprunt
JOIN Adherent ON Emprunt.id_adherent = Adherent.id
JOIN Livre ON Emprunt.id_livre = Livre.id;

#Vue contenant les informations des reservations
CREATE OR REPLACE VIEW vue_reservations AS
SELECT Reservation.id,
       Adherent.nom,
       Adherent.prenom,
       Livre.titre,
       Reservation.date_reservation,
       Reservation.id_adherent
FROM Reservation
JOIN Adherent ON Reservation.id_adherent = Adherent.id
JOIN Livre ON Reservation.id_livre = Livre.id;

#Modifie la vue penalite
CREATE OR REPLACE VIEW vue_penalites AS
SELECT Penalite.id,
       Adherent.nom,
       Adherent.prenom,
       Penalite.montant,
       Penalite.statut,
       Emprunt.id_adherent
FROM Penalite
JOIN Emprunt ON Penalite.id_emprunt = Emprunt.id
JOIN Adherent ON Emprunt.id_adherent = Adherent.id;