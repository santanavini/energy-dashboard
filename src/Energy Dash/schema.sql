-- schema.sql
PRAGMA foreign_keys = ON;

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    contracted_limit_kw REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE motor_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TIMESTAMP NOT NULL,
    motor_id TEXT,
    voltage REAL,
    current REAL,
    power_kw REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices úteis
CREATE INDEX idx_motor_timestamp ON motor_readings(timestamp);
CREATE INDEX idx_motor_id ON motor_readings(motor_id);
