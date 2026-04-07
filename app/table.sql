CREATE DATABASE IF NOT EXISTS shop;
USE shop;

CREATE TABLE IF NOT EXISTS orders (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    order_id    VARCHAR(50)    NOT NULL UNIQUE,
    user_id     VARCHAR(50)    NOT NULL,
    product     VARCHAR(100)   NOT NULL,
    quantity    INT            NOT NULL,
    price       DECIMAL(10, 2) NOT NULL,
    status      VARCHAR(20)    NOT NULL DEFAULT 'received',
    created_at  DATETIME       NOT NULL DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO orders (order_id, user_id, product, quantity, price, status, created_at) VALUES
    ('ord-0001', 'user_001', 'Mechanical Keyboard', 1, 129.99, 'received',  '2026-04-01 09:00:00'),
    ('ord-0002', 'user_002', 'USB-C Hub',           2,  45.00, 'processing','2026-04-01 10:15:00'),
    ('ord-0003', 'user_001', 'Wireless Mouse',      1,  39.99, 'completed', '2026-04-01 11:30:00'),
    ('ord-0004', 'user_003', 'Monitor Stand',       1,  89.00, 'received',  '2026-04-02 08:45:00'),
    ('ord-0005', 'user_004', 'Laptop Sleeve',       3,  25.50, 'completed', '2026-04-02 14:00:00');
