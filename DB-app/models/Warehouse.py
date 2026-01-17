from sqlalchemy import func
from models.schemas import Warehouse
from core import ma, db


def get_Warehouse():
    all_Warehouses = Warehouse.query.all()
    result = Warehouses_schema.dump(all_Warehouses)
    print(f"Found {len(result)} warehouses")  # Debug
    print(f"First warehouse: {result[0] if result else 'None'}")  # Debug
    return result

def add_Warehouse(Warehouse_Name, Address_ID):
    w = Warehouse(Warehouse_Name=Warehouse_Name,Address_ID=Address_ID)
    db.session.add(w)
    db.session.commit()
    return w.Warehouse_ID


def delete_Warehouse(id):
    # Deletes the data on the basis of unique id and
    # redirects to home page
    print(id)
    data = Warehouse.query.get(id)
    db.session.delete(data)
    db.session.commit()


class WarehouseSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Warehouse
        include_fk = True


Warehouse_schema = WarehouseSchema()
Warehouses_schema = WarehouseSchema(many=True)
