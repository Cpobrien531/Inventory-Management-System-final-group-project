from sqlalchemy import func
from models.schemas import Order_Item
from core import ma, db


def get_Order_Items():
    all_Order_Items = Order_Item.query.all()
    return Order_Items_schema.dump(all_Order_Items)


def add_Order_Item(Order_ID, Product_ID, Quantity, Subtotal):
    a = Order_Item(Order_ID=Order_ID, Product_ID=Product_ID, Quantity=Quantity, Subtotal=Subtotal,
                   last_update=func.now())
    db.session.add(a)
    db.session.commit()


def delete_Order_Item(id):
    # Deletes the data on the basis of unique id and
    # redirects to home page
    data = Order_Item.query.get(id)
    db.session.delete(data)
    db.session.commit()


class Order_ItemSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Order_Item


Order_Item_schema = Order_ItemSchema()
Order_Items_schema = Order_ItemSchema(many=True)
