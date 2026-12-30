CREATE DATABASE Bib_project;
use Bib_project;
-- creation des tables
create table Admin (
		id integer primary key auto_increment,
        nom varchar(50) not null,
        prenom varchar (50) not null,
        date_naissance date,
        email varchar (100) unique not null,
        motdepasse varchar(255) not null 
        );
create table Adherent(
		id integer primary key auto_increment,
        nom varchar(50) not null,
        prenom varchar (50) not null,
        date_naissance date,
        email varchar (100) unique not null,
        motdepasse varchar(255) not null ,
        statut ENUM('etudiant', 'professeur', 'externe') not null  
        );

create table demande_inscription (
		id integer primary key auto_increment,
        nom varchar(50) not null,
        prenom varchar (50) not null,
        date_naissance date,
        email varchar (100) not null,
        motdepasse varchar(255) not null ,
        type_adherent ENUM('etudiant', 'professeur', 'externe') not null ,
        statut ENUM('Accepte', 'Refuse', 'En attente') NOT NULL DEFAULT 'En attente',
        id_admin INT,
		FOREIGN KEY (id_admin) REFERENCES Admin(id) ON DELETE SET NULL
        );
create table Emprunt(
		id integer primary key auto_increment,
        date_debut date not null , 
        date_fin date not null ,
        id_adherent INT,
		id_livre INT NOT NULL,
		FOREIGN KEY (id_adherent) REFERENCES Adherent(id) ON DELETE SET NULL,
		FOREIGN KEY (id_livre) REFERENCES Livre(id) ON DELETE CASCADE
        );

 ALTER TABLE Emprunt
ADD statut ENUM('En cours', 'Rendu')
NOT NULL DEFAULT 'En cours';

create table livre(
		id integer primary key auto_increment,
        titre varchar(50) not null , 
        id_categorie int, 
       FOREIGN KEY (id_categorie) REFERENCES Categorie(id) ON DELETE SET NULL
);
ALTER TABLE livre
ADD COLUMN auteur VARCHAR(100);

create table categorie (
		id integer primary key auto_increment,
        titre varchar(50) unique not null
);
create table Reservation(
		id integer primary key auto_increment,
        date_reservation date not null , 
        id_adherent INT,
		id_livre INT NOT NULL,
		FOREIGN KEY (id_adherent) REFERENCES Adherent(id) ON DELETE SET NULL,
		FOREIGN KEY (id_livre) REFERENCES Livre(id) ON DELETE CASCADE
        );
create table Penalite (
			id integer primary key auto_increment,
            montant DECIMAL(10, 2) NOT NULL,
			statut ENUM('Payee', 'En attente') NOT NULL DEFAULT 'En attente',
			id_emprunt INT NOT NULL,
			FOREIGN KEY (id_emprunt) REFERENCES Emprunt(id) ON DELETE CASCADE
);
