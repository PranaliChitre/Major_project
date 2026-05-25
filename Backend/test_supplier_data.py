from inventory.database_service import inventory_db

conn = inventory_db.get_connection()
cursor = conn.cursor(dictionary=True)

# Check what data exists
cursor.execute('SELECT product_id, supplier_name, supplier_location, current_stock FROM inventory_master LIMIT 5')
rows = cursor.fetchall()

if not rows:
    print("[INFO] No inventory data found in database")
else:
    print("[INFO] Sample inventory data:")
    for row in rows:
        print(f"  Product: {row['product_id']}")
        print(f"    Supplier: '{row['supplier_name']}'")
        print(f"    Location: {row['supplier_location']}")
        print(f"    Stock: {row['current_stock']}")
        print()

cursor.close()
conn.close()
