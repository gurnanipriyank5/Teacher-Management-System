-- Copy and paste this into your MySQL client to set up the database.
CREATE DATABASE IF NOT EXISTS teacher_db;
USE teacher_db;

CREATE TABLE IF NOT EXISTS teachers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    subject VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE
);
