from app import app, db
from app.models import Category

categories = [
    "Фильмы", "Сериалы", "4K UHD", "Мультфильмы", "Аниме", "Докофильмы"
]

def add_categories():
    with app.app_context():
        for name in categories:
            if not Category.query.filter_by(name=name).first():
                cat = Category(name=name, description=f"Категория {name}")
                db.session.add(cat)
        db.session.commit()
        print("Категории добавлены")

if __name__ == '__main__':
    add_categories()
#кал
