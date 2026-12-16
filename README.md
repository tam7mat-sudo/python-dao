# python-dao

Ban DAO Python tu viet bang SQL thuan, khong dung thu vien ORM
(khong SQLAlchemy, khong Django ORM), theo mo hinh co so du lieu eshop
(`shop_db`: users, categories, products, orders, order_items).

## Cau truc

- `models/` — cac lop du lieu: User, Category, Product, Order, OrderItem
- `dao/` — moi bang mot DAO: insert / update / delete / find / find_all
- `db.py` — ket noi MySQL bang mysql-connector-python (driver, khong phai ORM)
- `schema.sql` — script tao database `shop_db`
- `main.py` — chuong trinh chay thu

## Cai dat va chay

1. Bat MySQL trong XAMPP, import `schema.sql` bang phpMyAdmin.
2. Cai thu vien ket noi:

   ```bash
   pip install -r requirements.txt
   ```

3. Chay:

   ```bash
   python main.py
   ```

Mac dinh ket noi `localhost:3306`, user `root`, mat khau trong, database
`shop_db`. Neu khac, dat bien moi truong `DB_HOST`, `DB_PORT`, `DB_USER`,
`DB_PASSWORD`, `DB_NAME`.
