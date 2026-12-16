from ..models.category import Category


def add_default_category(db, id):
    default_categories = [
        Category(user_id=id, name="Food"),
        Category(user_id=id, name="Transportation"),
        Category(user_id=id, name="Bills"),
        Category(user_id=id, name="Entertainment"),
        Category(user_id=id, name="Healthcare"),
    ]

    db.add_all(default_categories)
