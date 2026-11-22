-- AgriBot database schema (from Day 3 blueprint)
CREATE DATABASE IF NOT EXISTS agribot;
USE agribot;

CREATE TABLE IF NOT EXISTS sensor_readings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    soil_moisture FLOAT NOT NULL,
    temperature FLOAT,
    humidity FLOAT
);

CREATE TABLE IF NOT EXISTS pump_events (
    id INT AUTO_INCREMENT PRIMARY KEY,
    start_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    duration_minutes INT,
    trigger_type ENUM('manual', 'auto') NOT NULL
);

CREATE TABLE IF NOT EXISTS settings (
    chat_id BIGINT PRIMARY KEY,
    language VARCHAR(10) DEFAULT 'en',
    mode ENUM('manual', 'auto') DEFAULT 'manual',
    moisture_threshold FLOAT DEFAULT 30
);
