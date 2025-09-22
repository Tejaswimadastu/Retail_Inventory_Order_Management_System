from src.dao.order_dao import OrderDAO
class OrderError(Exception):
    pass
class OrderService:
    def __init__(self):
        self.dao=OrderDAO()
    def create_order(self,customer_id:int,items:list):
        try:
            return self.dao.create_order(customer_id,items)
        except ValueError as e:
            raise OrderError(str(e))
    def get_order_details(self,order_id:int):
        return self.dao.get_order_details(order_id)
    def list_orders_by_customer(self, customer_id: int):
        return self.dao.list_orders_by_customer(customer_id)
    def cancel_order(self, order_id: int):
        try:
            return self.dao.cancel_order(order_id)
        except ValueError as e:
            raise OrderError(str(e))

    def complete_order(self, order_id: int):
        return self.dao.complete_order(order_id)
