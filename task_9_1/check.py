@'
import sys
sys.path.insert(0, '.')

from task_9_1.database import engine, SessionLocal
from task_9_1.models import Base, Product

# Создаем таблицы
Base.metadata.create_all(bind=engine)

# Добавляем две записи
db = SessionLocal()
if db.query(Product).count() == 0:
    p1 = Product(title="Product 1", price=10.5, count=100)
    p2 = Product(title="Product 2", price=20.0, count=50)
    db.add(p1)
    db.add(p2)
    db.commit()
    print("Added 2 products")
else:
    print(f"Already have {db.query(Product).count()} products")

# Проверяем результат
print("\n" + "="*50)
print("TASK 9.1 VERIFICATION")
print("="*50)

print("\nTable columns:")
for col in Product.__table__.columns:
    not_null = "NOT NULL" if not col.nullable else "NULL"
    print(f"  {col.name}: {not_null}")

print("\nData:")
for p in db.query(Product).all():
    print(f'  {p.id}: {p.title} | price={p.price} | count={p.count} | description="{p.description}"')

db.close()
'@ | Out-File -FilePath "check.py" -Encoding utf8