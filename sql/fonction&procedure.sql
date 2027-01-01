use Bib_project;
#Creation des fonctions

#Calculer le nombre total demprunts dun adherent
DELIMITER //

CREATE FUNCTION nombre_emprunts(p_id_adherent INT)
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE nombre INT;

    SELECT COUNT(*) INTO nombre
    FROM Emprunt
    WHERE id_adherent = p_id_adherent;

    RETURN nombre;
END //

DELIMITER ;

SELECT nombre_emprunts(1);

#Calculer le montant total des penalites non payes par un adherent

DELIMITER //

CREATE FUNCTION total_penalites(p_id_adherent INT)
RETURNS DECIMAL(10,2)
READS SQL DATA
BEGIN
    DECLARE total DECIMAL(10,2);

    SELECT SUM(Penalite.montant) INTO total
    FROM Penalite
    JOIN Emprunt ON Penalite.id_emprunt = Emprunt.id
    WHERE Emprunt.id_adherent = p_id_adherent
    AND Penalite.statut = 'En attente';

    RETURN IFNULL(total, 0);
END //

DELIMITER ;
SELECT total_penalites(1);

# Afficher le nombre demprunt actifs 

DELIMITER //

CREATE FUNCTION nombre_emprunts_actifs(p_id_adherent INT)
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE nombre INT;

    SELECT COUNT(*) INTO nombre
    FROM Emprunt
    WHERE id_adherent = p_id_adherent
    AND statut = 'En cours';

    RETURN nombre;
END //

DELIMITER ;

SELECT nombre_emprunts_actifs(1);

# le nombre de penalite
DELIMITER //

CREATE FUNCTION total_penalites(p_id_adherent INT)
RETURNS DECIMAL(10,2)
READS SQL DATA
BEGIN
    DECLARE total DECIMAL(10,2);

    SELECT SUM(Penalite.montant) INTO total
    FROM Penalite
    JOIN Emprunt ON Penalite.id_emprunt = Emprunt.id
    WHERE Emprunt.id_adherent = p_id_adherent
    AND Penalite.statut = 'En attente';

    RETURN IFNULL(total, 0);
END //

DELIMITER ;

SELECT total_penalites(1);

# Les procedures

#enregistrer un emprunt tout en respectant la regle des cinq emprunts simultanes

DELIMITER //

CREATE PROCEDURE emprunter_livre(
    IN p_id_adherent INT,
    IN p_id_livre INT,
    IN p_date_debut DATE,
    IN p_date_fin DATE
)
BEGIN
    IF nombre_emprunts_actifs(p_id_adherent) < 5 THEN

        INSERT INTO Emprunt
        (id_adherent, id_livre, date_debut, date_fin)
        VALUES
        (p_id_adherent, p_id_livre, p_date_debut, p_date_fin);

    ELSE
        SELECT 'Limite de 5 emprunts atteinte';
    END IF;
END //

DELIMITER ;

CALL emprunter_livre(1, 2, '2026-12-30', '2027-01-10');

#Enregistrer le retour dun livre

DELIMITER //

CREATE PROCEDURE retourner_livre(IN p_id_emprunt INT)
BEGIN
    UPDATE Emprunt
    SET statut = 'Rendu'
    WHERE id = p_id_emprunt;
END //

DELIMITER ;

CALL retourner_livre(1);

#Reserver un livre

DELIMITER //

CREATE PROCEDURE reserver_livre(
    IN p_id_adherent INT,
    IN p_id_livre INT
)
BEGIN
    INSERT INTO Reservation
    (id_adherent, id_livre, date_reservation)
    VALUES
    (p_id_adherent, p_id_livre, CURDATE());
END //

DELIMITER ;

CALL reserver_livre(1, 2);

#Accepter une demande et ajouter un adherent

DELIMITER //

CREATE PROCEDURE valider_inscription(
    IN p_id_demande INT,
    IN p_id_admin INT
)
BEGIN
START TRANSACTION;
    INSERT INTO Adherent
    (nom, prenom, date_naissance, email, motdepasse, statut)
    SELECT nom, prenom, date_naissance, email, motdepasse, type_adherent
    FROM demande_inscription
    WHERE id = p_id_demande AND statut = 'En attente';

    UPDATE demande_inscription
    SET statut = 'Accepte', id_admin = p_id_admin
    WHERE id = p_id_demande AND statut = 'En attente';
    COMMIT;
END //

DELIMITER ;

CALL valider_inscription(1, 1);

DROP PROCEDURE IF EXISTS retourner_livre;

# Retourner un livre et ajouter une penalite en cas de retard

DELIMITER //

CREATE PROCEDURE retourner_livre(
    IN p_id_emprunt INT,
    IN p_date_retour DATE
)
BEGIN
    START TRANSACTION;

    INSERT INTO Penalite (montant, id_emprunt)
    SELECT DATEDIFF(p_date_retour, date_fin) * 5, id
    FROM Emprunt
    WHERE id = p_id_emprunt
    AND date_fin < p_date_retour
    AND statut = 'En cours';

    UPDATE Emprunt
    SET statut = 'Rendu'
    WHERE id = p_id_emprunt;

    COMMIT;
END //

DELIMITER ;

#Creation dun utilisateur pour notre application

CREATE USER 'Admin1'@'localhost'
IDENTIFIED BY 'admin1234';

GRANT SELECT, INSERT, UPDATE, DELETE, EXECUTE
ON bib_project.*
TO 'Admin1'@'localhost';

SHOW GRANTS FOR 'Admin1'@'localhost';


# emprunter_livre

DROP PROCEDURE IF EXISTS emprunter_livre;

DELIMITER //

CREATE PROCEDURE emprunter_livre(
    IN p_id_adherent INT,
    IN p_id_livre INT,
    IN p_date_debut DATE,
    IN p_date_fin DATE
)
BEGIN
    IF nombre_emprunts_actifs(p_id_adherent) >= 5 THEN
        SELECT 'Limite de 5 emprunts atteinte';

    ELSEIF DATEDIFF(p_date_fin, p_date_debut) < 1
        OR DATEDIFF(p_date_fin, p_date_debut) > 21 THEN
        SELECT 'Duree emprunt invalide';

    ELSEIF total_penalites(p_id_adherent) > 0 THEN
        SELECT 'Vous devez payer vos penalites';

    ELSEIF EXISTS (
        SELECT * FROM Emprunt
        WHERE id_livre = p_id_livre
        AND statut = 'En cours'
    ) THEN
        SELECT 'Livre non disponible';

    ELSE
        INSERT INTO Emprunt
        (id_adherent, id_livre, date_debut, date_fin)
        VALUES
        (p_id_adherent, p_id_livre, p_date_debut, p_date_fin);

        SELECT 'Emprunt ajoute';
    END IF;
END //

DELIMITER ;
