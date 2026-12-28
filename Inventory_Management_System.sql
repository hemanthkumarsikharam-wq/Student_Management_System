
CREATE DATABASE Inventory_DB;
USE Inventory_DB;

CREATE TABLE Categories (
    category_id INT PRIMARY KEY,
    category_name VARCHAR(50)
);

CREATE TABLE Suppliers (
    supplier_id INT PRIMARY KEY,
    supplier_name VARCHAR(100),
    phone VARCHAR(15)
);

CREATE TABLE Products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category_id INT,
    supplier_id INT,
    price DECIMAL(10,2),
    quantity INT,
    FOREIGN KEY (category_id) REFERENCES Categories(category_id),
    FOREIGN KEY (supplier_id) REFERENCES Suppliers(supplier_id),
    CHECK (price >= 0),
    CHECK (quantity >= 0)
);

CREATE TABLE Customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    phone VARCHAR(15)
);

CREATE TABLE Sales (
    sale_id INT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    quantity INT,
    sale_date DATE,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES Products(product_id),
    CHECK (quantity > 0)
);

INSERT INTO Categories VALUES
(1, 'Electronics'),
(2, 'Furniture'),
(3, 'Stationery');

INSERT INTO Suppliers VALUES
(1, 'ABC Suppliers', '9876543210'),
(2, 'Global Traders', '9876543211');

INSERT INTO Products VALUES
(101, 'Laptop', 1, 1, 50000, 20),
(102, 'Mouse', 1, 2, 500, 50),
(103, 'Chair', 2, 1, 3000, 15),
(104, 'Notebook', 3, 2, 50, 100);

INSERT INTO Customers VALUES
(1, 'Rahul', '9000000001'),
(2, 'Priya', '9000000002');

INSERT INTO Sales VALUES
(1, 1, 101, 2, '2026-12-15'),
(2, 2, 102, 3, '2026-12-16');
INSERT INTO Products VALUES
(105, 'Keyboard', 1, 1, 800, 30);
SELECT * FROM Products;
UPDATE Products
SET price = 900
WHERE product_id = 105;
DELETE FROM Products
WHERE product_id = 105;

SELECT
    p.product_name,
    c.category_name,
    p.price
FROM Products p
JOIN Categories c
ON p.category_id = c.category_id;

SELECT
    c.customer_name,
    p.product_name,
    s.quantity,
    p.price,
    s.quantity * p.price AS total
FROM Sales s
JOIN Customers c
ON s.customer_id = c.customer_id
JOIN Products p
ON s.product_id = p.product_id;

SELECT * FROM Products
WHERE price > (
    SELECT AVG(price) FROM Products
);

SELECT * FROM Products
WHERE price = (
    SELECT MAX(price) FROM Products
);

SELECT COUNT(*) AS total_products
FROM Products;

SELECT AVG(price) AS average_price
FROM Products;

SELECT MAX(price) AS highest_price
FROM Products;

SELECT MIN(price) AS lowest_price
FROM Products;

SELECT SUM(quantity) AS total_stock
FROM Products;

SELECT
    category_id,
    COUNT(*) AS total_products
FROM Products
GROUP BY category_id;

CREATE INDEX idx_product_name
ON Products(product_name);

CREATE INDEX idx_product_price
ON Products(price);

SHOW INDEX FROM Products;

START TRANSACTION;

UPDATE Products
SET quantity = quantity - 2
WHERE product_id = 101
AND quantity >= 2;
SELECT * FROM Products
WHERE product_id = 101;

COMMIT;

START TRANSACTION;

UPDATE Products
SET price = 99999
WHERE product_id = 101;

ROLLBACK;
SELECT * FROM Products;

SELECT
    product_name,
    price,
    quantity,
    price * quantity AS stock_value
FROM Products;

SELECT *
FROM Products
WHERE quantity < 20;
