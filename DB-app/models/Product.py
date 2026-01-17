from sqlalchemy import func
from models.schemas import Product
from core import ma, db


def get_Product(id=None):
    if id is None:
        all_Products = Product.query.all()
        result = Products_schema.dump(all_Products)
        print(f"Found {len(result)} products")  # Debug
        print(f"First product: {result[0] if result else 'None'}")  # Debug
        return result
    else:
        p = Product.query.get(id)
        return product_schema.dump(p)

def add_Product(SKU, Product_Name, Product_Stock, Sales_Price, Cost_Price, Min_Stock_Level, Image_ID):
    print("made it too product py")
    p = Product(SKU=SKU, Product_Name=Product_Name, Product_Stock=Product_Stock, Sales_Price=Sales_Price,Cost_Price=Cost_Price, Min_Stock_Level=Min_Stock_Level,Image_ID=Image_ID)
    db.session.add(p)
    db.session.commit()
    return p.Product_ID

def delete_Product(id):
    # Deletes the data on the basis of unique id and
    # redirects to home page
    data = Product.query.get(id)
    db.session.delete(data)
    db.session.commit()


class ProductSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product


Product_schema = ProductSchema()
Products_schema = ProductSchema(many=True)

