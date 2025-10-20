-- Create database
CREATE DATABASE IF NOT EXISTS telcox_db;
USE telcox_db;

-- Create customers table
CREATE TABLE IF NOT EXISTS customers (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    balance DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    data_consumption DECIMAL(10,2) NOT NULL DEFAULT 0.00, -- in GB
    minutes_consumption INT NOT NULL DEFAULT 0 -- in minutes
);

-- Insert sample data
INSERT INTO customers (name, balance, data_consumption, minutes_consumption) VALUES
('Diego Torres', 150.50, 25.3, 120),
('Kevin M', 75.20, 15.7, 80),
('Leinier M', 200.00, 50.0, 200),
('Adriel M', 45.80, 8.2, 45);