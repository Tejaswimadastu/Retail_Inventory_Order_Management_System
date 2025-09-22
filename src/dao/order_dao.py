from typing import Optional,Dict,List
from src.config import get_supabase
class OrderDAO:
    def __init__(self):
        self.sb=get_supabase()
    def create_order(self,customer_id:int,items:List[Dict])->Dict:
        customer=self.sb.table("customers").select("*").eq("cust_id",customer_id).limit(1).execute()
        if not customer.data:
            raise ValueError("Customer does not exist")
        total_amount=0
        for it in items:
            prod=self.sb.table("products").select("*").eq("prod_id",it["prod_id"]).limit(1).execute()
            if not prod.data:
                raise ValueError(f"Product ID {it['prod_id']} does not exist")
            if prod.data[0]["stock"] < it["quantity"]:
                raise ValueError(f"Not enough stock for product {prod.data[0]['name']}")
            it["price"] = prod.data[0]["price"]
            total_amount += it["price"] * it["quantity"]
        for it in items:
            self.sb.table("products").update({"stock": self.sb.table("products").select("stock").eq("prod_id", it["prod_id"]).execute().data[0]["stock"] - it["quantity"]}).eq("prod_id", it["prod_id"]).execute()

        # 4. Insert order
        order_payload = {
            "customer_id": customer_id,
            "status": "PLACED",
            "total_amount": total_amount
        }
        self.sb.table("orders").insert(order_payload).execute()
        # 5. get order id
        order_row=self.sb.table("orders").select("*").eq("customer_id",customer_id).order("order_id",reverse=True).limit(1).reverse()
        order_id = order_row.data[0]["order_id"]
        # 6. Insert order_items
        for it in items:
            self.sb.table("order_items").insert({
                "order_id": order_id,
                "prod_id": it["prod_id"],
                "quantity": it["quantity"],
                "price": it["price"]
            }).execute()

        return self.get_order_details(order_id)
    def get_order_details(self,order_id=int)->Optional[Dict]:
        order=self.sb.table("orders").select("*").eq("order_id",order_id).limit(1).execute()
        if not order.data:
            return None
        order=order.data[0]
        customer = self.sb.table("customers").select("*").eq("cust_id", order["customer_id"]).limit(1).execute().data[0]
        items = self.sb.table("order_items").select("*").eq("order_id", order_id).execute().data

        return {"order": order, "customer": customer, "items": items}
    def cancel_order(self,order_id:int)->Dict:
        order_row = self.sb.table("orders").select("*").eq("order_id", order_id).limit(1).execute()
        if not order_row.data:
            raise ValueError("Order not found")
        order = order_row.data[0]
        if order["status"] != "PLACED":
            raise ValueError("Only orders with status PLACED can be cancelled")
         # Restore stock
        items = self.sb.table("order_items").select("*").eq("order_id", order_id).execute().data
        for it in items:
            prod = self.sb.table("products").select("*").eq("prod_id", it["prod_id"]).limit(1).execute().data[0]
            self.sb.table("products").update({"stock": prod["stock"] + it["quantity"]}).eq("prod_id", it["prod_id"]).execute()

        # Update order status
        self.sb.table("orders").update({"status": "CANCELLED"}).eq("order_id", order_id).execute()

        return self.get_order_details(order_id)
    def complete_order(self,order_id:int)->Dict:
        self.sb.table("orders").update({"status": "COMPLETED"}).eq("order_id", order_id).execute()
        return self.get_order_details(order_id)
