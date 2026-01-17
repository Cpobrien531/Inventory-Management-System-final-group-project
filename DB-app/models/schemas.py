from sqlalchemy import DateTime
from core import db
from sqlalchemy.sql import func

# ---------------------------
# Models
# ---------------------------

class Address(db.Model):
    __tablename__ = 'address'
    
    Address_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Street = db.Column(db.String(50), nullable=False)
    City = db.Column(db.String(50), nullable=False)
    State = db.Column(db.String(20), nullable=True)
    Zip_Code = db.Column(db.String(10), nullable=True)


class Image(db.Model):
    __tablename__ = 'image'
    
    Image_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Imagelink = db.Column(db.String(255), unique=True, nullable=False)


class Warehouse(db.Model):
    __tablename__ = 'warehouse'

    Warehouse_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Warehouse_Name = db.Column(db.String(100), unique=True, nullable=False)
    Address_ID = db.Column(db.ForeignKey('address.Address_ID'), nullable=False)


class Shelf(db.Model):
    __tablename__ = 'shelf'

    Shelf_ID = db.Column(db.Integer, primary_key=True, autoincrement=True, unique=True)
    Bin_num = db.Column(db.String(20), unique=True, nullable=False)
    Shelf_num = db.Column(db.String(10), nullable=True)
    Aisle_num = db.Column(db.String(10), nullable=True)
    Warehouse_ID = db.Column(db.ForeignKey('warehouse.Warehouse_ID'), nullable=False)


class Supplier(db.Model):
    __tablename__ = 'supplier'

    Supplier_ID = db.Column(db.Integer, primary_key=True, autoincrement=True, unique=True)
    Supplier_Name = db.Column(db.String(100), nullable=False)
    Isle_id = db.Column(db.String(10), nullable=True)
    Address_ID = db.Column(db.ForeignKey('address.Address_ID'), nullable=False)


class Product(db.Model):
    __tablename__ = 'product'

    Product_ID = db.Column(db.Integer, primary_key=True, autoincrement=True, unique=True)
    Product_Name = db.Column(db.String(255), nullable=False)
    SKU = db.Column(db.String(50), unique=True, nullable=False)
    Product_Stock = db.Column(db.Integer, nullable=False)
    Sales_Price = db.Column(db.Integer, nullable=False)
    Cost_Price = db.Column(db.Integer, nullable=False)
    Min_Stock_Level = db.Column(db.Integer, nullable=False)
    Image_ID = db.Column(db.ForeignKey('image.Image_ID'), nullable=True)


class Product_Supplier(db.Model):
    __tablename__ = 'product_supplier'

    Product_ID = db.Column(db.ForeignKey('product.Product_ID'), primary_key=True, nullable=False)
    Supplier_ID = db.Column(db.ForeignKey('supplier.Supplier_ID'), primary_key=True, nullable=False)
    Supplier_Price = db.Column(db.Integer, nullable=False)


class Customer(db.Model):
    __tablename__ = 'customer'

    Customer_ID = db.Column(db.Integer, primary_key=True, autoincrement=True, unique=True)
    Customer_Firstname = db.Column(db.String(50), nullable=False)
    Customer_Lastname = db.Column(db.String(50), nullable=False)
    Address_ID = db.Column(db.ForeignKey('address.Address_ID'), nullable=False)


class Order(db.Model):
    __tablename__ = 'orders'

    Order_ID = db.Column(db.Integer, primary_key=True, autoincrement=True, unique=True)
    Customer_ID = db.Column(db.ForeignKey('customer.Customer_ID'), nullable=False)
    Warehouse_ID = db.Column(db.ForeignKey('warehouse.Warehouse_ID'), nullable=False)
    Tracking_Number = db.Column(db.Integer, nullable=True)
    Package_Status = db.Column(db.String(50), nullable=True)
    Total = db.Column(db.Integer, nullable=False)


class Order_Item(db.Model):
    __tablename__ = 'order_item'

    Order_Item_ID = db.Column(db.Integer, primary_key=True, autoincrement=True, unique=True)
    Order_ID = db.Column(db.ForeignKey('orders.Order_ID'), nullable=False)
    Product_ID = db.Column(db.ForeignKey('product.Product_ID'), nullable=False)
    Quantity = db.Column(db.Integer, nullable=False)
    Subtotal = db.Column(db.Integer, nullable=False)