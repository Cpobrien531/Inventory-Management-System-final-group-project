
from sqlalchemy import func
from models.schemas import Shelf
from core import ma, db

def get_shelves(): 
    all_shelves = Shelf.query.all()
    return shelves_schema.dump(all_shelves)

def add_shelf(Bin_num, Shelf_num, Aisle_num):
    s = Shelf(Bin_num=Bin_num, Shelf_num=Shelf_num, Aisle_num=Aisle_num, last_update=func.now())
    db.session.add(s)
    db.session.commit()

def delete_shelf(id):
	# Deletes the data on the basis of unique id and 
	# redirects to home page
	data = Shelf.query.get(id)
	db.session.delete(data)
	db.session.commit()
     
class ShelfSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Shelf

shelf_schema = ShelfSchema()
shelves_schema = ShelfSchema(many=True)

