from inventory.database_service import inventory_db

conn = inventory_db.get_connection()
cursor = conn.cursor(dictionary=True)

# Check if analysis_sessions table exists and has data
print("=== Checking analysis_sessions table ===")
cursor.execute("SELECT * FROM analysis_sessions ORDER BY created_at DESC LIMIT 3")
sessions = cursor.fetchall()
if sessions:
    for s in sessions:
        print(f"Session: {s['session_id']} | Products: {s['total_products']} | Predictions: {s['total_predictions']}")
else:
    print("[NO] NO sessions found!")

# Check if predictions table has data
print("\n=== Checking predictions table ===")
cursor.execute("SELECT COUNT(*) as count FROM predictions")
result = cursor.fetchone()
print(f"Total predictions in database: {result['count']}")

# Check latest session predictions
print("\n=== Latest session predictions ===")
cursor.execute("""
    SELECT
        product_id,
        AVG(predicted_demand) AS forecasted_demand,
        COUNT(*) as count
    FROM predictions
    WHERE session_id = (
        SELECT session_id
        FROM analysis_sessions
        ORDER BY created_at DESC
        LIMIT 1
    )
    GROUP BY product_id
""")
predictions = cursor.fetchall()
if predictions:
    print(f"Found {len(predictions)} products with forecasts:")
    for p in predictions[:5]:  # Show first 5
        print(f"  {p['product_id']}: {p['forecasted_demand']} units (count: {p['count']})")
else:
    print("[NO] NO predictions found for latest session!")

cursor.close()
conn.close()
