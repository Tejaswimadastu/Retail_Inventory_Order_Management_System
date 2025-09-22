from src.config import get_supabase
from datetime import datetime, timedelta
from collections import Counter

def _sb():
    return get_supabase()

# Top selling products
def top_selling_products(limit=5):
    resp = _sb().table("order_items").select("prod_id, quantity").execute()
    counts = Counter()
    for row in resp.data:
        counts[row["prod_id"]] += row["quantity"]
    top5 = counts.most_common(limit)
    return [{"prod_id": pid, "total_quantity": qty} for pid, qty in top5]

# Total revenue last month
def total_revenue_last_month():
    today = datetime.utcnow()
    first_day_last_month = (today.replace(day=1) - timedelta(days=1)).replace(day=1)
    last_day_last_month = today.replace(day=1) - timedelta(days=1)
    resp = _sb().table("payments").select("amount").eq("status","PAID")\
        .gte("paid_at", first_day_last_month.isoformat())\
        .lte("paid_at", last_day_last_month.isoformat()).execute()
    return sum([float(r["amount"]) for r in resp.data])

# Total orders per customer
def total_orders_per_customer():
    resp = _sb().table("orders").select("customer_id, order_id").execute()
    counts = Counter([o["customer_id"] for o in resp.data])
    return [{"customer_id": cid, "total_orders": cnt} for cid, cnt in counts.items()]

# Customers with more than min_orders
def frequent_customers(min_orders=2):
    counts = total_orders_per_customer()
    return [c for c in counts if c["total_orders"] > min_orders]
