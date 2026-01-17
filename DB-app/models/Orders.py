from sqlalchemy import func
from models.schemas import Order
from core import ma, db

def get_Orders():
    all_orders = Order.query.all()
    return order_schema.dump(all_orders)


def add_Order(Tracking_Number, Package_status, Total_cost):
    o = Order(Tracking_Number=Tracking_Number, Package_status=Package_status, Total_cost=Total_cost, last_update=func.now())
    db.session.add(o)
    db.session.commit()


def delete_Order(id):
    # Deletes the data on the basis of unique id and
    # redirects to home page
    data = Order.query.get(id)
    db.session.delete(data)
    db.session.commit()


class OrderSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Order


order_schema = OrderSchema()
orders_schema = OrderSchema(many=True)
