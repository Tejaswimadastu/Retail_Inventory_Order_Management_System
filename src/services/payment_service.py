from src.dao import payment_dao,order_dao
class PaymentError(Exception):
    pass

class PaymentService:
    def create_payment(self, order_id, amount):
        return payment_dao.create_payment(order_id, amount)

    def process_payment(self, order_id, method):
        payment = payment_dao.get_payment_by_order(order_id)
        if not payment:
            raise PaymentError("Payment record not found")
        if payment["status"] == "PAID":
            raise PaymentError("Payment already completed")
        payment_dao.update_payment(payment["payment_id"], "PAID", method)
        # Update order status to COMPLETED
        order_dao.update_order_status(order_id, "COMPLETED")
        return payment_dao.get_payment_by_order(order_id)

    def refund_payment(self, order_id):
        payment = payment_dao.get_payment_by_order(order_id)
        if not payment:
            raise PaymentError("Payment record not found")
        payment_dao.update_payment(payment["payment_id"], "REFUNDED")
        return payment_dao.get_payment_by_order(order_id)