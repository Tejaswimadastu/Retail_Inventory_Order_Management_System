from src.dao.customer_dao import CustomerDAO
class CustomerError(Exception):
    pass
class CustomerServices:
    def __init__(self):
        self.dao=CustomerDAO()
    def add_customer(self,name:str,email:str,phone:str,city:str|None=None):
        try:
            return self.dao.create_customer(name, email, phone, city)
        except ValueError as e:
            raise CustomerError(str(e))
    def update_customer(self, cust_id: int, phone: str | None = None, city: str | None = None):
        fields = {}
        if phone: fields["phone"] = phone
        if city: fields["city"] = city
        if not fields:
            raise CustomerError("No fields to update")
        return self.dao.update_customer(cust_id, fields)

    def delete_customer(self, cust_id: int):
        try:
            return self.dao.delete_customer(cust_id)
        except ValueError as e:
            raise CustomerError(str(e))

    def list_customers(self, limit: int = 100):
        return self.dao.list_customers(limit)

    def search_customers(self, email: str | None = None, city: str | None = None):
        return self.dao.search_customers(email, city)

        