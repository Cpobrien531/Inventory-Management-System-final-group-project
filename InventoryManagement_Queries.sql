USE Inventory;

-- Product Stock - returns quanity of all Product
Select Product_Name, Product_Stock
from Product

-- Product Location - returns the location of a given product
Select Warehouse_ID, Bin_ID, Aisle
from Shelf
where Shelf_ID = (
    Select Shelf_ID
    from product
    where Product_Name = ('Wireless Mouse') -- place holder for functionality 
);

-- Incoming Shipments - returns the names and price of incoming products 
Select p.Product_Name, s.Supplier_Name, ps.Supplier_Price
from Product_Supplier ps
inner join product p on ps.Product_ID = p.Product_ID
inner join supplier s on ps.Supplier_ID = s.Supplier_ID;

-- Outgoing Shipments - returns shiping info for purcheses 
Select o.Tracking_Number, o.Package_Status, o.customer_LastName, o.Total_Price
from Orders o
inner join Customer c on o.Customer_ID = c.Customer_ID
order by o.Order_Date desc

-- Product Price - returns price of a product when given an ID
Select Sales_Price, Product_Name
from product
where Product_ID = ('2'); -- place holder for functionality

-- Supplier List - returns a list of suppliers and there products
Select s.Supplier_Name, p.Product_Name, p.SKU, ps.Supplier_Price
from supplier s
inner join Product_Supplier ps on s.Supplier_ID = ps.Supplier_ID
inner join product p on ps.Product_ID = p.Product_ID
order by s.Supplier_Name, p.Product_Name;