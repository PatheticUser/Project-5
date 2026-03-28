import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL").replace("postgresql://", "postgresql+psycopg://"))

# Prepare all data in memory first
print("Preparing batch data...")
data = [
    {"name": f"Product_{i}", "price": i * 0.5, "date": "2026-03-28"} 
    for i in range(10000)
]

print("Executing batch insert...")
with engine.begin() as conn:
    conn.execute(text("TRUNCATE TABLE sales_data"))
    # Passing a list to execute() triggers a high-performance "executemany"
    conn.execute(
        text("INSERT INTO sales_data (product_name, price, sale_date) VALUES (:name, :price, :date)"),
        data
    )

print("Success! 10,000 rows inserted in a few seconds.")