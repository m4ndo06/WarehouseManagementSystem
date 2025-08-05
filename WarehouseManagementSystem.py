from abc import ABC, abstractmethod

class Part(ABC):
    def __init__(self, part_id: str, name: str, price: float, quantity: int):
        self.part_id = part_id
        self.name = name
        self.price = price
        self.quantity = quantity
    @abstractmethod
    def __str__(self):
        pass
    
    def get_total_value(self):
        return f"Value: {self.price * self.quantity}"


class ElectricalPart(Part):
    def __init__(self, part_id: str, name: str, price: float, quantity: int, voltage: int, power_rating: str):
        super().__init__(part_id, name, price, quantity)
        self.voltage = voltage
        self.power_rating = power_rating

    def __str__(self):
        return f"Part ID: {self.part_id}, Name: {self.name}, Price: ${self.price}, Quantity: {self.quantity}, Voltage: {self.voltage}V, Power Rating: {self.power_rating}"

class MechanicalPart(Part):
    def __init__(self, part_id: str, name: str, price: float, quantity: int, material: str, weight: float):
        super().__init__(part_id, name, price, quantity)
        self.material = material
        self.weight = weight

    def __str__(self):
        return f"Part ID: {self.part_id}, Name: {self.name}, Price: ${self.price}, Quantity: {self.quantity}, Material: {self.material}, Weight: {self.weight}kg"

class ConsumablePart(Part):
    def __init__(self, part_id: str, name: str, price: float, quantity: int, expiry_date: str, unit_type: str):
        super().__init__(part_id, name, price, quantity)
        self.expiry_date = expiry_date
        self.unit_type = unit_type

    def __str__(self):
        return f"Part ID: {self.part_id}, Name: {self.name}, Price: ${self.price}, Quantity: {self.quantity}, Expiry Date: {self.expiry_date}, Unit Type: {self.unit_type}"


class Customer():
    def __init__(self, customer_id: str, name: str, email: str):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.purchase_history = []

    def __str__(self):
        return f"Customer ID: {self.customer_id}, Name: {self.name}, Email: {self.email}, Purchase History: {self.purchase_history}"
    
    def add_purchase(self, date: str, part_name: str, quantity: int):
        self.date = date
        self.part_name = part_name
        self.quantity = quantity
        self.purchase_history.append(f"Date: {self.date} Part Name: {self.part_name}, Quantity: {self.quantity}")
      
class Warehouse():
    def __init__(self):
        self.parts = {}
        self.customers = {}

    def AddParts(self, part):
        self.parts[part.part_id] = part
    
    def AddCustomers(self, customer):
        self.customer[customer.customer_id] = customer



