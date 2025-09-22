from src.config import get_supabase
from datetime import datetime
def _sb():
    return get_supabase()

def create_payment(order_id, amount):
    payload = {
        "order_id": order_id,
        "amount": amount,
        "status": "PENDING",
        "method": None,
        "paid_at": None
    }
    _sb().table("payments").insert(payload).execute()
    resp = _sb().table("payments").select("*").eq("order_id", order_id).limit(1).execute()
    return resp.data[0] if resp.data else None

def get_payment_by_order(order_id):
    resp = _sb().table("payments").select("*").eq("order_id", order_id).limit(1).execute()
    return resp.data[0] if resp.data else None

def update_payment(payment_id, status, method=None):
    payload = {"status": status}
    if method:
        payload["method"] = method
        payload["paid_at"] = datetime.utcnow().isoformat()
    _sb().table("payments").update(payload).eq("payment_id", payment_id).execute()
    resp = _sb().table("payments").select("*").eq("payment_id", payment_id).limit(1).execute()
    return resp.data[0] if resp.data else None