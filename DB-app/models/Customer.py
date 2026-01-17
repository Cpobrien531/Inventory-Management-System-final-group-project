from sqlalchemy import func
from models.schemas import Customer
from core import ma, db


def get_Customers():
    all_Customers = Customer.query.all()
    result = Customers_schema.dump(all_Customers)
    print(f"Found {len(result)} customers")  # Debug
    print(f"First customer: {result[0] if result else 'None'}")  # Debug
    return result


def add_Customer(Customer_Firstname, Customer_Lastname, Address_ID):
    c = Customer(Customer_Firstname=Customer_Firstname, Customer_Lastname=Customer_Lastname, Address_ID=Address_ID)
    db.session.add(c)
    db.session.commit()
    return c.Customer_ID


def delete_Customer(id):
    # Deletes the data on the basis of unique id and
    # redirects to home page
    data = Customer.query.get(id)
    print(data)
    db.session.delete(data)
    db.session.commit()


class CustomerSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Customer
        include_fk = True


Customer_schema = CustomerSchema()
Customers_schema = CustomerSchema(many=True)
