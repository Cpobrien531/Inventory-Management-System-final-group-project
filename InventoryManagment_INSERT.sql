USE Inventory;

-- Insert for Address table
INSERT INTO Address (Street, City, State, Zip_Code) VALUES
('123 Main Street', 'Nashville', 'TN', '37201'),
('456 Oak Avenue', 'Memphis', 'TN', '38103'),
('789 Pine Road', 'Knoxville', 'TN', '37902'),
('321 Elm Boulevard', 'Chattanooga', 'TN', '37402'),
('654 Maple Drive', 'Franklin', 'TN', '37064');

-- Insert for Image table
INSERT INTO Image (ImageLink) VALUES
('https://example.com/images/product1.jpg'),
('https://example.com/images/product2.jpg'),
('https://example.com/images/product3.jpg'),
('https://example.com/images/product4.jpg'),
('https://example.com/images/product5.jpg');

-- Insert Warehouse table
INSERT INTO Warehouse (Warehouse_Name, Address_ID) VALUES
('Nashville Distribution Center', 1),
('Memphis Fulfillment Hub', 2),
('Knoxville Storage Facility', 3);

-- Insert for Shelf table
INSERT INTO Shelf (Warehouse_ID, Bin, Shelf_num, Aisle_num) VALUES
(1, '101', '1', '1'),
(1, '102', '1', '1'),
(1, '201', '2', '1'),
(2, '301', '3', '2'),
(2, '401', '4', '2'),
(3, '501', '5', '3');

-- Insert Supplier table
INSERT INTO Supplier (Supplier_Name, Address_ID) VALUES
('Tech Supplies Inc', 4),
('Office Goods Wholesale', 5),
('Hardware Direct', NULL);

-- Insert Product table
INSERT INTO Product (SKU, Product_Name, Product_Stock, Sales_Price, Cost_Price, Min_Stock_Level, Image_ID) VALUES
('SKU-001', 'Wireless Mouse', 150, 29.99, 15.00, 20, 1),
('SKU-002', 'USB Keyboard', 200, 49.99, 25.00, 30, 2),
('SKU-003', 'Monitor 24 inch', 75, 199.99, 120.00, 10, 3),
('SKU-004', 'Laptop Stand', 100, 39.99, 20.00, 15, 4),
('SKU-005', 'Webcam HD', 50, 79.99, 45.00, 10, 5);

-- Insert supplier product table
INSERT INTO Product_Supplier (Product_ID, Supplier_ID, Supplier_Price) VALUES
(1, 1, 14.50),
(2, 1, 24.00),
(3, 2, 115.00),
(4, 2, 19.50),
(5, 3, 43.00),
(1, 2, 15.25);

-- Insert  Customer table
INSERT INTO Customer (Customer_FirstName,Customer_LastName, Address_ID) VALUES
('John', 'Smith', 1),
('Jane', 'Doe', 2),
('Bob', 'Johnson', 3),
('Alice', 'Williams', NULL),
('Charlie', 'Brown', 4);

-- Insert test data for Orders table
INSERT INTO Orders (Customer_ID, Order_Date, Warehouse_ID, Tracking_Number, Package_Status, Total_Price) VALUES
(1, '2024-10-01 10:30:00', 1, 'TRK1001234567', 'Delivered', 109.97),
(2, '2024-10-05 14:15:00', 2, 'TRK1001234568', 'Shipped', 199.99),
(3, '2024-10-08 09:45:00', 1, 'TRK1001234569', 'Processing', 149.97),
(4, '2024-10-09 16:20:00', 3, 'TRK1001234570', 'Pending', 49.99),
(5, '2024-10-09 11:00:00', 2, NULL, 'Pending', 159.98);

-- Insert for Order_Items table
INSERT INTO Order_Item (Order_ID, Product_ID, Quantity, Unit_Price, Subtotal) VALUES
-- Order 1: 2 Wireless Mouse + 1 USB Keyboard = $109.97 
(1, 1, 2, 29.99, 59.98),  -- 2 Wireless Mouse
(1, 2, 1, 49.99, 49.99),  -- 1 USB Keyboard 

-- Order 2: 1 Monitor
(2, 3, 1, 199.99, 199.99),  -- 1 Monitor 24 inch

-- Order 3: 1 Laptop Stand + 1 Webcam + 1 Wireless Mouse = $149.97 
(3, 4, 1, 39.99, 39.99),   -- 1 Laptop Stand
(3, 5, 1, 79.99, 79.99),   -- 1 Webcam
(3, 1, 1, 29.99, 29.99),   -- 1 Wireless Mouse

-- Order 4: 1 USB Keyboard
(4, 2, 1, 49.99, 49.99),   -- 1 USB Keyboard

-- Order 5: 2 Webcam HD
(5, 5, 2, 79.99, 159.98);  -- 2 Webcam HD