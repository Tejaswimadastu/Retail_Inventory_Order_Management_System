# src/cli/main.py
import argparse
import json
from src.services.product_service import ProductService, ProductError
from src.services.customer_service import CustomerServices, CustomerError
from src.services.order_service import OrderService, OrderError
from src.services import order_service
from src.services.payment_service import PaymentService, PaymentError
from src.dao import report_dao

# Service instances
product_service = ProductService()
customer_service = CustomerServices()
payment_service = PaymentService()
order_service = OrderService()

# ----------------- Product Commands -----------------
def cmd_product_add(args):
    try:
        p = product_service.add_product(args.name, args.sku, args.price, args.stock, args.category)
        print("Created product:")
        print(json.dumps(p, indent=2, default=str))
    except ProductError as e:
        print("Validation error:", e)
    except Exception as e:
        print("Error:", e)

def cmd_product_list(args):
    ps = product_service.list_products(limit=args.limit, category=args.category)
    print(json.dumps(ps, indent=2, default=str))


# ----------------- Customer Commands -----------------
def cmd_customer_add(args):
    try:
        c = customer_service.add_customer(args.name, args.email, args.phone, args.city)
        print("Created customer:")
        print(json.dumps(c, indent=2, default=str))
    except CustomerError as e:
        print("Error:", e)
    except Exception as e:
        print("Error:", e)

def cmd_customer_update(args):
    try:
        updated = customer_service.update_customer(args.id, phone=args.phone, city=args.city)
        print("Customer updated:")
        print(json.dumps(updated, indent=2, default=str))
    except CustomerError as e:
        print("Error:", e)

def cmd_customer_delete(args):
    try:
        deleted = customer_service.delete_customer(args.id)
        print("Customer deleted:")
        print(json.dumps(deleted, indent=2, default=str))
    except CustomerError as e:
        print("Error:", e)

def cmd_customer_list(args):
    customers = customer_service.list_customers(limit=args.limit)
    print(json.dumps(customers, indent=2, default=str))

def cmd_customer_search(args):
    results = customer_service.search_customers(email=args.email, city=args.city)
    print(json.dumps(results, indent=2, default=str))


# ----------------- Order Commands -----------------
def cmd_order_create(args):
    items = []
    for item in args.item:
        try:
            pid, qty = item.split(":")
            items.append({"prod_id": int(pid), "quantity": int(qty)})
        except Exception:
            print("Invalid item format:", item)
            return
    try:
        ord = order_service.create_order(args.customer, items)
        print("Order created:")
        print(json.dumps(ord, indent=2, default=str))
        # Automatically create PENDING payment
        from src.dao import order_dao
        total_amount = order_dao.get_order_total(ord["order_id"])
        payment_service.create_payment(ord["order_id"], total_amount)
    except Exception as e:
        print("Error:", e)

def cmd_order_show(args):
    try:
        o = order_service.get_order_details(args.order)
        print(json.dumps(o, indent=2, default=str))
    except Exception as e:
        print("Error:", e)

def cmd_order_cancel(args):
    try:
        o = order_service.cancel_order(args.order)
        print("Order cancelled (updated):")
        print(json.dumps(o, indent=2, default=str))
        # Refund payment if exists
        payment_service.refund_payment(args.order)
    except Exception as e:
        print("Error:", e)


# ----------------- Payment Commands -----------------
def cmd_payment_process(args):
    try:
        p = payment_service.process_payment(args.order, args.method)
        print("Payment processed:")
        print(json.dumps(p, indent=2, default=str))
    except PaymentError as e:
        print("Error:", e)

def cmd_payment_refund(args):
    try:
        p = payment_service.refund_payment(args.order)
        print("Payment refunded:")
        print(json.dumps(p, indent=2, default=str))
    except PaymentError as e:
        print("Error:", e)


# ----------------- Reporting Commands -----------------
def cmd_report_top_products(args):
    data = report_dao.top_selling_products(limit=args.limit)
    print(json.dumps(data, indent=2, default=str))

def cmd_report_total_revenue(args):
    revenue = report_dao.total_revenue_last_month()
    print(f"Total revenue last month: {revenue}")

def cmd_report_orders_per_customer(args):
    data = report_dao.total_orders_per_customer()
    print(json.dumps(data, indent=2, default=str))

def cmd_report_frequent_customers(args):
    data = report_dao.frequent_customers(min_orders=args.min_orders)
    print(json.dumps(data, indent=2, default=str))


# ----------------- CLI Parser -----------------
def build_parser():
    parser = argparse.ArgumentParser(prog="retail-cli", description="Retail CLI - manage products, customers, orders, payments, and reports")
    sub = parser.add_subparsers(dest="cmd", help="Commands")

    # --- Product ---
    p_prod = sub.add_parser("product", help="Product operations")
    pprod_sub = p_prod.add_subparsers(dest="action", help="Product actions")
    addp = pprod_sub.add_parser("add", help="Add a new product")
    addp.add_argument("--name", required=True)
    addp.add_argument("--sku", required=True)
    addp.add_argument("--price", type=float, required=True)
    addp.add_argument("--stock", type=int, default=0)
    addp.add_argument("--category", default=None)
    addp.set_defaults(func=cmd_product_add)
    listp = pprod_sub.add_parser("list", help="List products")
    listp.add_argument("--limit", type=int, default=100)
    listp.add_argument("--category", default=None)
    listp.set_defaults(func=cmd_product_list)

    # --- Customer ---
    pcust = sub.add_parser("customer", help="Customer operations")
    pcust_sub = pcust.add_subparsers(dest="action", help="Customer actions")
    addc = pcust_sub.add_parser("add")
    addc.add_argument("--name", required=True)
    addc.add_argument("--email", required=True)
    addc.add_argument("--phone", required=True)
    addc.add_argument("--city", default=None)
    addc.set_defaults(func=cmd_customer_add)
    updatec = pcust_sub.add_parser("update")
    updatec.add_argument("--id", type=int, required=True)
    updatec.add_argument("--phone", default=None)
    updatec.add_argument("--city", default=None)
    updatec.set_defaults(func=cmd_customer_update)
    deletec = pcust_sub.add_parser("delete")
    deletec.add_argument("--id", type=int, required=True)
    deletec.set_defaults(func=cmd_customer_delete)
    listc = pcust_sub.add_parser("list")
    listc.add_argument("--limit", type=int, default=100)
    listc.set_defaults(func=cmd_customer_list)
    searchc = pcust_sub.add_parser("search")
    searchc.add_argument("--email", default=None)
    searchc.add_argument("--city", default=None)
    searchc.set_defaults(func=cmd_customer_search)

    # --- Order ---
    porder = sub.add_parser("order", help="Order operations")
    porder_sub = porder.add_subparsers(dest="action", help="Order actions")
    createo = porder_sub.add_parser("create")
    createo.add_argument("--customer", type=int, required=True)
    createo.add_argument("--item", required=True, nargs="+", help="prod_id:qty (repeatable)")
    createo.set_defaults(func=cmd_order_create)
    showo = porder_sub.add_parser("show")
    showo.add_argument("--order", type=int, required=True)
    showo.set_defaults(func=cmd_order_show)
    cano = porder_sub.add_parser("cancel")
    cano.add_argument("--order", type=int, required=True)
    cano.set_defaults(func=cmd_order_cancel)

    # --- Payment ---
    ppay = sub.add_parser("payment", help="Payment operations")
    ppay_sub = ppay.add_subparsers(dest="action")
    proc = ppay_sub.add_parser("process")
    proc.add_argument("--order", type=int, required=True)
    proc.add_argument("--method", required=True, choices=["Cash", "Card", "UPI"])
    proc.set_defaults(func=cmd_payment_process)
    refund = ppay_sub.add_parser("refund")
    refund.add_argument("--order", type=int, required=True)
    refund.set_defaults(func=cmd_payment_refund)

    # --- Report ---
    preport = sub.add_parser("report", help="Reporting operations")
    preport_sub = preport.add_subparsers(dest="action")
    top5 = preport_sub.add_parser("top-products")
    top5.add_argument("--limit", type=int, default=5)
    top5.set_defaults(func=cmd_report_top_products)
    revenue = preport_sub.add_parser("revenue")
    revenue.set_defaults(func=cmd_report_total_revenue)
    orders = preport_sub.add_parser("orders-per-customer")
    orders.set_defaults(func=cmd_report_orders_per_customer)
    freq = preport_sub.add_parser("frequent-customers")
    freq.add_argument("--min-orders", type=int, default=2)
    freq.set_defaults(func=cmd_report_frequent_customers)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    if not hasattr(args, "func"):
        parser.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
