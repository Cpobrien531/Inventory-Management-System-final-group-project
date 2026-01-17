DROP DATABASE IF EXISTS Inventory;
CREATE DATABASE Inventory;
USE Inventory;

SET FOREIGN_KEY_CHECKS=0;

-- ADDRESS TABLE
CREATE TABLE Address (
    Address_ID INT AUTO_INCREMENT PRIMARY KEY,
    Street VARCHAR(100) NOT NULL,
    City VARCHAR(50) NOT NULL,
    State VARCHAR(2) NOT NULL,
    Zip_Code VARCHAR(10),
    CHECK (LENGTH(State) = 2),
    CHECK (Zip_Code IS NULL OR LENGTH(Zip_Code) >= 5)
);

-- IMAGE TABLE
CREATE TABLE Image (
    Image_ID INT AUTO_INCREMENT PRIMARY KEY, 
    ImageLink VARCHAR(255) NOT NULL UNIQUE
);

-- WAREHOUSE TABLE
CREATE TABLE Warehouse (
    Warehouse_ID INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    Warehouse_Name VARCHAR(100) NOT NULL UNIQUE,
    Address_ID INT NOT NULL,
    FOREIGN KEY (Address_ID) REFERENCES Address(Address_ID)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);

-- SHELF TABLE
CREATE TABLE Shelf (
    Shelf_ID INT AUTO_INCREMENT PRIMARY KEY,
    Warehouse_ID INT UNSIGNED NOT NULL,
    Shelf_num VARCHAR(20), 
    Bin VARCHAR(20),
    Aisle_num VARCHAR(10),
    FOREIGN KEY (Warehouse_ID) REFERENCES Warehouse(Warehouse_ID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    UNIQUE (Warehouse_ID, Bin, Aisle_num)
);

-- SUPPLIER TABLE
CREATE TABLE Supplier (
    Supplier_ID INT AUTO_INCREMENT PRIMARY KEY,
    Supplier_Name VARCHAR(100) NOT NULL,
    Address_ID INT,
    FOREIGN KEY (Address_ID) REFERENCES Address(Address_ID)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

-- PRODUCT TABLE
CREATE TABLE Product (
    Product_ID INT AUTO_INCREMENT PRIMARY KEY,
    SKU VARCHAR(50) NOT NULL UNIQUE,
    Product_Name VARCHAR(100) NOT NULL,
    Product_Stock INT DEFAULT 0,
    Sales_Price DECIMAL(10,2) NOT NULL,
    Cost_Price DECIMAL(10,2),
    Min_Stock_Level INT DEFAULT 0,
    Image_ID INT,
    FOREIGN KEY (Image_ID) REFERENCES Image(Image_ID)
        ON DELETE SET NULL
        ON UPDATE CASCADE,
    CHECK (Product_Stock >= 0),
    CHECK (Sales_Price > 0),
    CHECK (Cost_Price IS NULL OR Cost_Price >= 0),
    CHECK (Min_Stock_Level >= 0)
);

-- PRODUCT-SUPPLIER TABLE
CREATE TABLE Product_Supplier (
    Product_ID INT NOT NULL,
    Supplier_ID INT NOT NULL,
    Supplier_Price DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (Product_ID, Supplier_ID),
    FOREIGN KEY (Product_ID) REFERENCES Product(Product_ID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (Supplier_ID) REFERENCES Supplier(Supplier_ID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    CHECK (Supplier_Price > 0)
);

-- CUSTOMER TABLE
CREATE TABLE Customer (
    Customer_ID INT AUTO_INCREMENT PRIMARY KEY,
    Customer_Firstname VARCHAR(100) NOT NULL,
    Customer_Lastname VARCHAR(100) NOT NULL,
    Address_ID INT,
    FOREIGN KEY (Address_ID) REFERENCES Address(Address_ID)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

-- ORDERS TABLE (renamed from "Order" to avoid SQL keyword)
CREATE TABLE Orders (
    Order_ID INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    Customer_ID INT NOT NULL,
    Order_Date DATETIME DEFAULT CURRENT_TIMESTAMP,
    Warehouse_ID INT UNSIGNED NOT NULL,
    Tracking_Number VARCHAR(50) UNIQUE,
    Package_Status VARCHAR(20) DEFAULT 'Pending',
    Total_Price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (Customer_ID) REFERENCES Customer(Customer_ID)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    FOREIGN KEY (Warehouse_ID) REFERENCES Warehouse(Warehouse_ID)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    CHECK (Total_Price >= 0),
    CHECK (Package_Status IN ('Pending', 'Processing', 'Shipped', 'Delivered', 'Cancelled', 'Returned'))
);

-- ORDER ITEM TABLE
CREATE TABLE Order_Item (
    Order_Item_ID INT AUTO_INCREMENT PRIMARY KEY,
    Order_ID INT UNSIGNED NOT NULL,
    Product_ID INT NOT NULL,
    Quantity INT NOT NULL,
    Unit_Price DECIMAL(10,2) NOT NULL,
    Subtotal DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (Order_ID) REFERENCES Orders(Order_ID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (Product_ID) REFERENCES Product(Product_ID)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    CHECK (Quantity > 0),
    CHECK (Unit_Price > 0),
    CHECK (Subtotal >= 0)
);

SET FOREIGN_KEY_CHECKS=1;
