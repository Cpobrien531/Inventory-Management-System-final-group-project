from sqlalchemy import func
from models.schemas import Address
from core import ma, db


def get_Address():
    all_Addresses = Address.query.all()
    result = Addresses_schema.dump(all_Addresses)
    print(f"Found {len(result)} addresses")  # Debug
    print(f"First address: {result[0] if result else 'None'}")  # Debug
    return result

def add_Address(Street, City, State, Zip_Code):
    a = Address(Street=Street, City=City, State=State, Zip_Code=Zip_Code)
    db.session.add(a)
    db.session.commit()
    return a.Address_ID

def delete_Address(id):
    # Deletes the data on the basis of unique id and
    # redirects to home page
    data = Address.query.get(id)
    print(data)
    db.session.delete(data)
    db.session.commit()


class AddressSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Address


Address_schema = AddressSchema()
Addresses_schema = AddressSchema(many=True)
