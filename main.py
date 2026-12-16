"""Chay truc tiep: python main.py

Can MySQL dang chay (XAMPP) va database shop_db da import schema.sql.
"""
from dao import CategoryDao, ProductDao
from models import Category


def main():
    category_dao = CategoryDao()

    print("=== Danh sach danh muc ===")
    categories = category_dao.find_all()
    if not categories:
        new_id = category_dao.insert(Category(name="Dien thoai", thumbnail=None))
        print(f"Bang trong, da them danh muc mau id={new_id}")
        categories = category_dao.find_all()
    for category in categories:
        print(category)

    print("\n=== Tim danh muc theo id ===")
    first = category_dao.find(categories[0].id)
    print(first)

    print("\n=== Danh sach san pham ===")
    for product in ProductDao().find_all():
        print(product)


if __name__ == "__main__":
    main()
