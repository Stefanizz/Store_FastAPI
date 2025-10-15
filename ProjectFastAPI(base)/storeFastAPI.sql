CREATE DATABASE storeFastAPI_db;

USE storeFastAPI_db;

CREATE TABLE products (
	id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR (100),
    price FLOAT,
    quantity INT);