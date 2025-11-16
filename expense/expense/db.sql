CREATE SCHEMA `cash_caddy`;
USE cash_caddy;
-- created loign and sign up thing.
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    phone_number VARCHAR(15),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_login DATETIME
);
-- User financial profiles (salary, savings goals)
CREATE TABLE IF NOT EXISTS user_financial_profile (
    profile_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    monthly_salary DECIMAL(12, 2) NOT NULL,
    monthly_savings_goal DECIMAL(12, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'USD',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Expense categories
CREATE TABLE IF NOT EXISTS expense_categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    category_name VARCHAR(50) NOT NULL,
    description VARCHAR(255),
    is_system_category BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    UNIQUE KEY (user_id, category_name)
);
-- First create a system user
INSERT INTO users (full_name, email, password) 
VALUES ('System', 'system@cashcaddy.com', 'secure_hashed_password');

-- Get the system user ID
SET @system_user_id = LAST_INSERT_ID();

-- Now insert categories with the system user ID
INSERT INTO expense_categories (user_id, category_name, description, is_system_category)
VALUES 
    (@system_user_id, 'Food', 'Groceries, dining out, etc.', TRUE),
    (@system_user_id, 'Transport', 'Public transport, fuel, etc.', TRUE),
    (@system_user_id, 'Housing', 'Rent, mortgage, utilities', TRUE),
    (@system_user_id, 'Entertainment', 'Movies, subscriptions, etc.', TRUE),
    (@system_user_id, 'Healthcare', 'Medical expenses', TRUE),
    (@system_user_id, 'Education', 'Courses, books, etc.', TRUE),
    (@system_user_id, 'Shopping', 'Clothing, electronics, etc.', TRUE),
    (@system_user_id, 'Other', 'Miscellaneous expenses', TRUE);

-- Expenses table
CREATE TABLE IF NOT EXISTS expenses (
    expense_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    description VARCHAR(255),
    expense_date DATE NOT NULL,
    is_recurring BOOLEAN DEFAULT FALSE,
    recurrence_pattern VARCHAR(50),
    next_recurrence_date DATE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES expense_categories(category_id)
);

-- Income table (for additional income beyond salary)
CREATE TABLE IF NOT EXISTS income (
    income_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    source VARCHAR(100) NOT NULL,
    income_date DATE NOT NULL,
    is_recurring BOOLEAN DEFAULT FALSE,
    recurrence_pattern VARCHAR(50),
    next_recurrence_date DATE,
    notes VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Savings table (for tracking savings deposits)
CREATE TABLE IF NOT EXISTS savings (
    saving_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    description VARCHAR(255),
    saving_date DATE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Budgets table (for category-specific budgets)
CREATE TABLE IF NOT EXISTS budgets (
    budget_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    year INT NOT NULL,
    month INT NOT NULL CHECK (month BETWEEN 1 AND 12),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES expense_categories(category_id),
    UNIQUE KEY (user_id, category_id, year, month)
    );
    ALTER TABLE users ADD COLUMN is_onboarded BOOLEAN DEFAULT FALSE;