-- Insertion des valeurs pour le test

INSERT INTO Admin VALUES
    (NULL, 'mohamed', 'sossey', '2005-02-01', 'mohamedsosseyalaoui@gmail.com','pass123'),
    (NULL, 'Ismail', 'Lamraoui', '2004-02-01', 'ismaillamraoui@gmail.com','pass456');
    
--  Catégories
INSERT INTO categorie (titre) VALUES 
    ('Informatique'),
    ('Roman'),
    ('Histoire'),
    ('Sciences');

--  Adhérents
INSERT INTO Adherent (nom, prenom, date_naissance, email, motdepasse) VALUES 
    ('El Amrani', 'Youssef', '2003-05-14', 'youssef.elamrani@gmail.com', 'pass123'),
    ('Bennani', 'Salma', '2002-11-22', 'salma.bennani@gmail.com', 'pass456'),
    ('Tazi', 'Karim', '1998-03-08', 'karim.tazi@gmail.com', 'pass789');

--  Demandes d'inscription
INSERT INTO demande_inscription (nom, prenom, date_naissance, email, motdepasse, statut, id_admin) VALUES 
    ('El Amrani', 'Youssef', '2003-05-14', 'youssef.elamrani@gmail.com', 'pass123', 'Accepte', 1),
    ('Bennani', 'Salma', '2002-11-22', 'salma.bennani@gmail.com', 'pass456', 'Accepte', 2),
    ('Fassi', 'Amina', '2004-07-19', 'amina.fassi@gmail.com', 'pass789', 'En attente', NULL),
    ('Chraibi', 'Omar', '2001-01-30', 'omar.chraibi@gmail.com', 'pass000', 'Refuse', 1);

--  Livres 
INSERT INTO livre (titre, id_categorie) VALUES 
    ('Apprendre SQL', 1),
    ('Clean Code', 1),
    ('Les Misérables', 2),
    ('Histoire du Maroc', 3),
    ('Une brève histoire du temps', 4);

-- Emprunts 
INSERT INTO Emprunt (date_debut, date_fin, id_adherent, id_livre) VALUES 
    ('2026-12-01', '2026-12-15', 1, 1),
    ('2026-12-05', '2026-12-19', 2, 3),
    ('2026-12-10', '2026-12-24', 3, 4);
    
-- Réservations
INSERT INTO Reservation (date_reservation, id_adherent, id_livre) VALUES 
    ('2026-12-20', 1, 2),
    ('2026-12-22', 2, 5);

-- Pénalités
INSERT INTO Penalite (montant, statut, id_emprunt) VALUES 
    (50.00, 'En attente', 1),
    (20.00, 'Payee', 2);
    
select * from categorie;
show databases;