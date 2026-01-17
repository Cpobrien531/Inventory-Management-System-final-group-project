from sqlalchemy import func
from models.schemas import Supplier
from core import ma, db


def get_suppliers():
    all_suppliers = Supplier.query.all()
    return suppliers_schema.dump(all_suppliers)


def add_supplier(Supplier_Name):
    s = Supplier(Supplier_Name=Supplier_Name, last_update=func.now())
    db.session.add(s)
    db.session.commit()


def delete_supplier(id):
    # Deletes the data on the basis of unique id and
    # redirects to home page
    data = Supplier.query.get(id)
    db.session.delete(data)
    db.session.commit()


class SupplierSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Supplier


supplier_schema = SupplierSchema()
suppliers_schema = SupplierSchema(many=True)
