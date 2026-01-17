from sqlalchemy import text
from core import ma, db

def product_location(): 
    product_loc = db.session.execute(text
    ("""Select Warehouse_ID, Bin_num, Shelf_num, Aisle_num
from Shelf
where Shelf_ID = (
    Select Shelf_ID
    from product
    where Product_Name = ('Wireless Mouse') 
);"""))
    return product_loc

def incoming_shipments(): 
    incoming_ship = db.session.execute(text
    ("""Select p.Product_Name, s.Supplier_Name, ps.Supplier_Price
    From Product_Supplier ps
    Inner join product p on ps.Product_ID = p.Product_ID
    Inner join supplier s on ps.Supplier_ID = s.Supplier_ID;"""))
    return incoming_ship

def outgoing_shipments():
    outgoing_ship = db.session.execute(text
    ("""Select o.Tracking_Number, o.Package_Status, o.customer_LastName, o.Total_Price
    From Orders o
    Inner join Customer c on o.Customer_ID = c.Customer_ID
    Order by o.Order_Date desc;"""))
    return outgoing_ship

def product_price():
    product_pr = db.session.execute(text
    ("""Select Sales_Price, Product_Name
    From product
    Where Product_ID = ('2');"""))
    return product_pr

def supplier_list():
    supplier_lt = db.session.execute(text
    ("""Select s.Supplier_Name, p.Product_Name, p.SKU, ps.Supplier_Price
    From supplier s
    Inner join Product_Supplier ps on s.Supplier_ID = ps.Supplier_ID
    Inner join product p on ps.Product_ID = p.Product_ID
    Order by s.Supplier_Name, p.Product_Name;"""))
    return supplier_lt

