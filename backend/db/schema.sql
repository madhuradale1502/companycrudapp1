-- Department table
CREATE TABLE department (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

-- Employee table
CREATE TABLE employee (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    department_id INT REFERENCES department(id) ON DELETE SET NULL,
    manager_id INT REFERENCES employee(id) ON DELETE SET NULL
);
INSERT INTO department (name, location) VALUES
('HR', 'Mumbai'),
('IT', 'Pune');

INSERT INTO employee (name, email, department_id) VALUES
('Alice', 'alice@example.com', 1),
('Bob', 'bob@example.com', 2);
# pyright: ignore[reportMissingImports]