from sqlalchemy import func
from models.schemas import Product_Supplier
from core import ma, db


def get_product_supplier():
    all_product_supplier = Product_Supplier.query.all()
    return Product_Supplier_schema.dump(all_product_supplier)


def add_product_supplier(Supplier_ID, Supplier_Price):
    s = Product_Supplier(Supplier_ID=Supplier_ID, Supplier_Price=Supplier_Price, last_update=func.now())
    db.session.add(s)
    db.session.commit()


def delete_product_supplier(id):
    # Deletes the data on the basis of unique id and
    # redirects to home page
    data = Product_Supplier.query.get(id)
    db.session.delete(data)
    db.session.commit()


class Product_suppliersSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product_Supplier


Product_supplier_schema = Product_suppliersSchema()
Product_suppliers_schema = Product_suppliersSchema(many=True)
