import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL").replace("postgresql://", "postgresql+psycopg://"))

# The 'chunksize' parameter turns the result into an iterator
query = "SELECT * FROM sales_data"
chunk_iter = pd.read_sql(query, engine, chunksize=2) 

print("Processing data in chunks...")
for i, chunk in enumerate(chunk_iter):
    print(f"\n--- Chunk {i+1} ---")
    # This is where you would do cleaning or ML preprocessing
    print(chunk)