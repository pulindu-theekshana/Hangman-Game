-- Create the database if it doesn't exist
CREATE DATABASE IF NOT EXISTS hangman_db;
USE hangman_db;

-- Table to hold the game vocabulary
CREATE TABLE IF NOT EXISTS words (
    id INT AUTO_INCREMENT PRIMARY KEY,
    word VARCHAR(50) NOT NULL UNIQUE
);

-- Table to track player performance and high scores
CREATE TABLE IF NOT EXISTS leaderboard (
    id INT AUTO_INCREMENT PRIMARY KEY,
    player_name VARCHAR(50) NOT NULL,
    score INT NOT NULL,
    date_played TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);