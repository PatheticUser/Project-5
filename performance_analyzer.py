import pandas as pd
import time
import os
from sqlalchemy import create_engine
import adbc_driver_postgresql.dbapi
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("DATABASE_URL")

def timer(name, func):
    start = time.time()
    df = func()
    end = time.time()
    print(f"[{name}] Pulled {len(df)} rows in {end - start:.4f} seconds")

# 1. Legacy psycopg2
def run_psycopg2():
    eng = create_engine(url.replace("postgresql://", "postgresql+psycopg2://"))
    return pd.read_sql("SELECT * FROM sales_data", eng)

# 2. Modern psycopg3
def run_psycopg3():
    eng = create_engine(url.replace("postgresql://", "postgresql+psycopg://"))
    return pd.read_sql("SELECT * FROM sales_data", eng)

# 3. Fastest (ADBC)
def run_adbc():
    with adbc_driver_postgresql.dbapi.connect(url) as conn:
        return pd.read_sql("SELECT * FROM sales_data", conn)

print("--- STARTING BENCHMARK ---")
timer("Legacy Psycopg2", run_psycopg2)
timer("Modern Psycopg3", run_psycopg3)
timer("Fastest ADBC    ", run_adbc)