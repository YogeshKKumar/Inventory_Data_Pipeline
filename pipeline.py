import pandas as pd
from sqlalchemy import create_engine
from db_config import get_connection
from datetime import datetime

# CSV file path
inventory_file = "inventory_data.csv"

print("🚀 Starting ETL pipeline...")

# ---------- Extract ----------
try:
    df = pd.read_csv(inventory_file)
    print(f"🔹 Extracted {len(df)} rows from {inventory_file}")
    print(df)
except Exception as e:
    print("Error loading CSV:", e)
    exit()

# ---------- Transform ----------
df['last_updated'] = datetime.now()
print("🔹 Transformation complete")
print(df)

# ---------- Load ----------
try:
    conn = get_connection()
    if conn is None:
        print("❌ Cannot connect to database. Exiting...")
        exit()

    engine = create_engine("mysql+mysqlconnector://root:your_pass@localhost/inventory_db")
    df.to_sql('products', con=engine, if_exists='replace', index=False)
    print("✅ Data loaded into MySQL successfully!")
except Exception as e:
    print("❌ Error loading to MySQL:", e)
finally:
    if conn:
        conn.close()
