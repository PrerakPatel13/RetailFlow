import psycopg2
import os

# Connect to your local PostgreSQL database
conn = psycopg2.connect(
    host="db.ypexsquxpmxlygbubbnl.supabase.co", 
    database="postgres", 
    user="postgres", 
    password="My@123sqlpost", # The password you set during EDB installation
    port="5432"
)
cursor = conn.cursor()

# Replace with the exact path to the 'data' folder on your Windows machine
csv_dir = r"C:\Users\prera\Desktop\Coding\DE_Project\DE_Project\walmart_dataset\data" 
tables = ["customers", "stores", "products", "employees", "orders", "order_items"]

for table in tables:
    file_path = os.path.join(csv_dir, f"{table}.csv")
    with open(file_path, 'r', encoding='utf-8') as f:
        cursor.copy_expert(f"COPY raw.{table} FROM STDIN WITH CSV HEADER", f)
        print(f"Loaded {table} successfully.")

conn.commit()
cursor.close()
conn.close()