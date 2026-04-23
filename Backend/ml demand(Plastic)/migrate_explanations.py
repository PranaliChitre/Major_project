import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv('../.env')

try:
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', 'root'),
        database=os.getenv('DB_NAME', 'chainlink_pro')
    )
    cursor = conn.cursor()
    
    columns = [
        ('demand_indicators', 'LONGTEXT'),
        ('risk_assessment', 'LONGTEXT'),
        ('feature_analysis', 'LONGTEXT'),
        ('prediction_quality', 'LONGTEXT'),
        ('unique_product_characteristics', 'LONGTEXT'),
        ('product_context', 'LONGTEXT')
    ]
    
    for col, col_type in columns:
        try:
            cursor.execute(f"ALTER TABLE explanations ADD COLUMN {col} {col_type}")
            print(f"Added {col}")
        except Exception as e:
            print(f"Column {col} already exists or error: {e}")
            
    conn.commit()
    print("Migration complete")
    
except Exception as e:
    print(f"Migration failed: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
