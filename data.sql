DROP DATABASE IF EXISTS delivery_db;
CREATE DATABASE delivery_db;
USE delivery_db;

SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS platezhi;
DROP TABLE IF EXISTS history_posylok;
DROP TABLE IF EXISTS dostavky;
DROP TABLE IF EXISTS operatori;
DROP TABLE IF EXISTS kureri;
DROP TABLE IF EXISTS posylky;
DROP TABLE IF EXISTS posylky_types;
DROP TABLE IF EXISTS korystuvachi;
DROP TABLE IF EXISTS viddilennia;
DROP TABLE IF EXISTS cities;

SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE cities (
    id_city INT PRIMARY KEY,
    city_name VARCHAR(100),
    region VARCHAR(45)
);

CREATE TABLE viddilennia (
    id_viddilennia INT PRIMARY KEY,
    city VARCHAR(45),
    adress VARCHAR(70),
    phone VARCHAR(20),
    id_city INT,
    FOREIGN KEY (id_city) REFERENCES cities(id_city)
);

CREATE TABLE korystuvachi (
    id_korystuvachi INT PRIMARY KEY,
    name VARCHAR(45),
    surname VARCHAR(45),
    phone VARCHAR(20),
    email VARCHAR(70)
);

CREATE TABLE posylky_types (
    id_type INT PRIMARY KEY,
    type_name VARCHAR(45)
);

CREATE TABLE posylky (
    id_posylky INT PRIMARY KEY,
    description VARCHAR(200),
    weight DECIMAL(6,2),
    status VARCHAR(45),
    id_vidpravnyka INT,
    id_otrymuvacha INT,
    id_type INT,
    FOREIGN KEY (id_vidpravnyka) REFERENCES korystuvachi(id_korystuvachi),
    FOREIGN KEY (id_otrymuvacha) REFERENCES korystuvachi(id_korystuvachi),
    FOREIGN KEY (id_type) REFERENCES posylky_types(id_type)
);

CREATE TABLE kureri (
    id_kureri INT PRIMARY KEY,
    name VARCHAR(45),
    surname VARCHAR(45),
    phone VARCHAR(45)
);

CREATE TABLE operatori (
    id_operatori INT PRIMARY KEY,
    name VARCHAR(45),
    surname VARCHAR(45),
    id_viddilennia INT,
    FOREIGN KEY (id_viddilennia) REFERENCES viddilennia(id_viddilennia)
);

CREATE TABLE dostavky (
    id_dostavky INT PRIMARY KEY,
    id_posylky INT,
    id_vidprav_viddil INT,
    id_otrym_viddil INT,
    id_kurera INT,
    data_vidpravlennia DATE,
    data_dostavky DATE,
    FOREIGN KEY (id_posylky) REFERENCES posylky(id_posylky),
    FOREIGN KEY (id_vidprav_viddil) REFERENCES viddilennia(id_viddilennia),
    FOREIGN KEY (id_otrym_viddil) REFERENCES viddilennia(id_viddilennia),
    FOREIGN KEY (id_kurera) REFERENCES kureri(id_kureri)
);

CREATE TABLE history_posylok (
    id_history INT PRIMARY KEY,
    id_posylky INT,
    id_viddilennia INT,
    status VARCHAR(45),
    FOREIGN KEY (id_posylky) REFERENCES posylky(id_posylky),
    FOREIGN KEY (id_viddilennia) REFERENCES viddilennia(id_viddilennia)
);

CREATE TABLE platezhi (
    id_oplata INT PRIMARY KEY,
    id_posylky INT,
    suma DECIMAL(10,2),
    data_platizhu DATE,
    sposib_oplaty VARCHAR(45),
    FOREIGN KEY (id_posylky) REFERENCES posylky(id_posylky)
);

CREATE INDEX idx_kor_phone ON korystuvachi(phone);
CREATE INDEX idx_pos_status ON posylky(status);

INSERT INTO cities VALUES
(1, 'Kyiv', 'Kyivska'),
(2, 'Lviv', 'Lvivska'),
(3, 'Odesa', 'Odeska'),
(4, 'Rivne', 'Rivnenska'),
(5, 'Kharkiv', 'Kharkivska'),
(6, 'Dnipro', 'Dnipropetrovska'),
(7, 'Ternopil', 'Ternopilska'),
(8, 'Zhytomyr', 'Zhytomyrska'),
(9, 'Poltava', 'Poltavska'),
(10,'Uzhhorod','Zakarpatska'),
(11,'Chernihiv','Chernihivska'),
(12,'Sumy','Sumska'),
(13,'Mykolaiv','Mykolaivska'),
(14,'Vinnytsia','Vinnytska'),
(15,'Cherkasy','Cherkaska');

INSERT INTO viddilennia VALUES
(1,'Kyiv','Volodymyrska 10','380111111',1),
(2,'Kyiv','Khreshchatyk 22','380111222',1),
(3,'Lviv','Shevchenka 3','380222333',2),
(4,'Odesa','Deribasivska 14','380333444',3),
(5,'Rivne','Soborna 7','380444555',4),
(6,'Kharkiv','Sumska 8','380555666',5),
(7,'Dnipro','Yavornytskoho 11','380666777',6),
(8,'Ternopil','Holovna 15','380777888',7),
(9,'Zhytomyr','Peremohy 19','380888999',8),
(10,'Poltava','Korpusna 5','380999000',9),
(11,'Uzhhorod','Kyivska 77','380121212',10),
(12,'Chernihiv','Mazepy 9','380131313',11),
(13,'Sumy','Pokrovska 41','380141414',12),
(14,'Mykolaiv','Centralna 25','380151515',13),
(15,'Vinnytsia','Soborna 31','380161616',14);

INSERT INTO korystuvachi VALUES
(1,'Ivan','Petrenko','380111111','ivan@mail.com'),
(2,'Olya','Shevchenko','380222222','olya@mail.com'),
(3,'Maksym','Hnatenko','380333333','maks@gmail.com'),
(4,'Yulia','Tkach','380444444','yulia@gmail.com'),
(5,'Andriy','Lysenko','380555555','andriy@mail.com'),
(6,'Kateryna','Bondar','380666666','katya@mail.com'),
(7,'Petro','Rudenko','380777777','petro@mail.com'),
(8,'Nazar','Serdiuk','380888888','nazar@mail.com'),
(9,'Oksana','Melnuk','380999999','oksana@mail.com'),
(10,'Taras','Pavlenko','380101010','taras@mail.com'),
(11,'Lidiya','Prokopchuk','380202020','lida@mail.com'),
(12,'Serhiy','Koval','380303030','koval@mail.com'),
(13,'Maria','Stepanets','380404040','masha@mail.com'),
(14,'Vasyl','Tkachenko','380505050','vasyl@mail.com'),
(15,'Anna','Sydorenko','380606060','anna@mail.com');

INSERT INTO posylky_types VALUES
(1,'Standard'),
(2,'Express'),
(3,'Fragile'),
(4,'Heavy'),
(5,'Economy'),
(6,'International'),
(7,'Local'),
(8,'Oversized'),
(9,'Liquid'),
(10,'Electronics'),
(11,'Clothes'),
(12,'Documents'),
(13,'Gift'),
(14,'Return'),
(15,'Premium');

INSERT INTO posylky VALUES
(1,'Books',2.5,'Created',1,2,1),
(2,'Laptop',3.1,'Delivered',2,1,2),
(3,'Clothes',1.2,'On the way',3,4,11),
(4,'Documents',0.3,'Created',5,6,12),
(5,'Shoes',1.4,'Delivered',7,8,11),
(6,'Phone',0.5,'On the way',9,10,10),
(7,'Gift',2.0,'Delivered',11,12,13),
(8,'Cosmetics',0.9,'On the way',13,14,9),
(9,'Printer',6.5,'Created',15,1,4),
(10,'TV',10.0,'On the way',2,3,8),
(11,'Glass set',3.3,'Created',4,5,3),
(12,'Bike parts',8.8,'On the way',6,7,4),
(13,'Jacket',1.0,'Delivered',8,9,11),
(14,'Gift box',2.7,'Delivered',10,11,13),
(15,'Perfume',0.4,'Created',12,13,9);

INSERT INTO kureri VALUES
(1,'Andriy','Sydorov','380999111'),
(2,'Petro','Ivanov','380999222'),
(3,'Semen','Krupa','380999333'),
(4,'Roman','Kyrylchuk','380999444'),
(5,'Ruslan','Korol','380999555'),
(6,'Oleksandr','Prytula','380999666'),
(7,'Vitaliy','Bereza','380999777'),
(8,'Dmytro','Savchuk','380999888'),
(9,'Igor','Nazaruk','380999999'),
(10,'Yaroslav','Duda','380111222'),
(11,'Denys','Loboda','380222333'),
(12,'Pavlo','Makar','380333444'),
(13,'Illia','Bondar','380444555'),
(14,'Vlad','Tymchuk','380555666'),
(15,'Mykhailo','Vovk','380666777');

INSERT INTO operatori VALUES
(1,'Katya','Bondar',1),
(2,'Roma','Slobodyan',2),
(3,'Nina','Tkach',3),
(4,'Svitlana','Orlyk',4),
(5,'Bogdan','Klymenko',5),
(6,'Marta','Shevchuk',6),
(7,'Oleh','Zadorozhnyi',7),
(8,'Alina','Protsiv',8),
(9,'Inna','Hordiychuk',9),
(10,'Sergiy','Lopukh',10),
(11,'Olha','Bilyk',11),
(12,'Nazar','Tymoshenko',12),
(13,'Iryna','Moroz',13),
(14,'Valentyna','Sydor',14),
(15,'Taras','Hlushko',15);

INSERT INTO dostavky VALUES
(1,1,1,2,1,'2024-01-01','2024-01-03'),
(2,2,2,3,2,'2024-01-02','2024-01-05'),
(3,3,3,4,3,'2024-01-03','2024-01-06'),
(4,4,4,5,4,'2024-01-04','2024-01-07'),
(5,5,5,6,5,'2024-01-05','2024-01-08'),
(6,6,6,7,6,'2024-01-06','2024-01-10'),
(7,7,7,8,7,'2024-01-07','2024-01-11'),
(8,8,8,9,8,'2024-01-08','2024-01-12'),
(9,9,9,10,9,'2024-01-09','2024-01-13'),
(10,10,10,11,10,'2024-01-10','2024-01-14'),
(11,11,11,12,11,'2024-01-11','2024-01-15'),
(12,12,12,13,12,'2024-01-12','2024-01-16'),
(13,13,13,14,13,'2024-01-13','2024-01-17'),
(14,14,14,15,14,'2024-01-14','2024-01-18'),
(15,15,15,1,15,'2024-01-15','2024-01-20');

INSERT INTO history_posylok VALUES
(1,1,1,'Created'),
(2,2,2,'Delivered'),
(3,3,3,'On the way'),
(4,4,4,'Created'),
(5,5,5,'Delivered'),
(6,6,6,'On the way'),
(7,7,7,'Delivered'),
(8,8,8,'Created'),
(9,9,9,'On the way'),
(10,10,10,'Created'),
(11,11,11,'Created'),
(12,12,12,'On the way'),
(13,13,13,'Delivered'),
(14,14,14,'Delivered'),
(15,15,15,'Created');

INSERT INTO platezhi VALUES
(1,1,150.00,'2024-01-02','Online'),
(2,2,200.00,'2024-01-05','Cash'),
(3,3,50.50,'2024-01-06','Card'),
(4,4,75.00,'2024-01-07','Online'),
(5,5,120.00,'2024-01-08','Cash'),
(6,6,300.00,'2024-01-09','Card'),
(7,7,45.00,'2024-01-10','Online'),
(8,8,99.99,'2024-01-11','Card'),
(9,9,180.00,'2024-01-12','Cash'),
(10,10,250.00,'2024-01-13','Online'),
(11,11,60.00,'2024-01-14','Card'),
(12,12,15.00,'2024-01-15','Cash'),
(13,13,220.00,'2024-01-16','Online'),
(14,14,89.50,'2024-01-17','Card'),
(15,15,130.00,'2024-01-18','Cash');
