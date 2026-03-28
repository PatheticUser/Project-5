import pandas as pd
from sqlalchemy import create_engine
import adbc_driver_postgresql.dbapi
import os
from dotenv import load_dotenv

# 1. Load your credentials from the .env file
load_dotenv()
db_url = os.getenv("DATABASE_URL")

# --- APPROACH A: Legacy (psycopg2) ---
# Format: postgresql+psycopg2://user:pass@host/dbname
legacy_engine = create_engine(db_url.replace("postgresql://", "postgresql+psycopg2://"))
df_legacy = pd.read_sql("SELECT * FROM sales_data", legacy_engine)
print("Legacy (psycopg2) Loaded.")

# --- APPROACH B: Modern (psycopg3) ---
# Format: postgresql+psycopg://user:pass@host/dbname (psycopg3 uses just 'psycopg')
modern_engine = create_engine(db_url.replace("postgresql://", "postgresql+psycopg://"))
df_modern = pd.read_sql("SELECT * FROM sales_data", modern_engine)
print("Modern (psycopg3) Loaded.")

# --- APPROACH C: Cutting-Edge (ADBC) ---
# ADBC doesn't use SQLAlchemy; it talks directly to the DB for max speed.
with adbc_driver_postgresql.dbapi.connect(db_url) as conn:
    df_adbc = pd.read_sql("SELECT * FROM sales_data", conn)
print("Fastest (ADBC) Loaded.")

print("\nSample Data from ADBC:")
print(df_adbc.head())