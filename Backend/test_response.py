import json
from inventory.router import router
from inventory.database_service import inventory_db
from inventory.services import calculate_inventory_status

# Simulate what the router returns for warehouse 1
warehouse = inventory_db.get_warehouse(1)
print("Warehouse:", json.dumps(warehouse, indent=2, default=str))

inventory_rows = inventory_db.get_inventory_by_warehouse(1)
print(f"\nTotal products in warehouse 1: {len(inventory_rows)}")

if inventory_rows:
    print("\nFirst product from database:")
    print(json.dumps(inventory_rows[0], indent=2, default=str))
    
    # Simulate the calculation with this product
    item = inventory_rows[0]
    calc = calculate_inventory_status(
        current_stock=item['current_stock'],
        global_forecasted_demand=0,  # No forecasts
        lead_time=item['lead_time'],
        demand_weight=0.60,
        supplier_name=item.get('supplier_name') or ""
    )
    print("\nCalculated inventory status:")
    print(json.dumps(calc, indent=2, default=str))
    
    print("\nFinal product object that will be sent to frontend:")
    product_obj = {
        "product_id": item["product_id"],
        "current_stock": item["current_stock"],
        "global_forecasted_demand": calc["global_forecasted_demand"],
        "warehouse_demand": calc["warehouse_demand"],
        "supplier_name": item.get("supplier_name") or "",
        "supplier_location": item.get("supplier_location", "Mumbai"),
        "supplier_risk": calc["supplier_risk_level"],
        "risk_multiplier": calc["risk_multiplier"],
        "daily_demand": calc["daily_demand"],
        "safety_stock": calc["safety_stock"],
        "ROP": calc["ROP"],
        "status": calc["status"],
        "suggested_action": calc["suggested_action"]
    }
    print(json.dumps(product_obj, indent=2))
