from sqlalchemy import func
from models.schemas import Image
from core import ma, db


def get_Images():
    all_Images = Image.query.all()
    return Images_schema.dump(all_Images)


def add_Image(Image_ID, ImageLink):
    a = Image(Image_ID=Image_ID, ImageLink=ImageLink, last_update=func.now())
    db.session.add(a)
    db.session.commit()


def delete_Image(id):
    # Deletes the data on the basis of unique id and
    # redirects to home page
    data = Image.query.get(id)
    db.session.delete(data)
    db.session.commit()


class ImageSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Image


Image_schema = ImageSchema()
Images_schema = ImageSchema(many=True)
