#ali ahmed mohamed khalil 25020433

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return str(self.building_number) + " " + self.street + ", " + self.city

class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self._description = ""
        self._weight = 0
        self._delivery_fee = 0
        self._destination = destination
        self.description = description
        self.weight = weight
        self._set_delivery_fee(delivery_fee)

    @property
    def tracking_code(self):
        return self._tracking_code

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if value.strip() == "":
            print("Description cannot be empty. Value not changed.")
        else:
            self._description = value

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value <= 0:
            print("Weight must be greater than 0. Value not changed.")
        else:
            self._weight = value

    @property
    def delivery_fee(self):
        return self._delivery_fee

    def _set_delivery_fee(self, value):
        self._delivery_fee = value

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        self._destination = value

    @property
    def estimated_cost(self):
        return self._delivery_fee + (self._weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._set_delivery_fee(new_fee)

    def print_shipment(self):
        print("Tracking Code  :", self.tracking_code)
        print("Description    :", self.description)
        print("Weight         :", self.weight, "kg")
        print("Delivery Fee   :", self.delivery_fee)
        print("Destination    :", self.destination.get_full_address())
        print("Estimated Cost :", self.estimated_cost)

class DeliveryCenter:
    def __init__(self):
        self._shipments = [None] * 10

    def __getitem__(self, index):
        if index < 0 or index >= 10:
            return None
        return self._shipments[index]

    def __setitem__(self, index, shipment):
        if index < 0 or index >= 10:
            return
        self._shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(10):
            if self._shipments[i] is None:
                self._shipments[i] = shipment
                return True
        return False

def read_text(message):
    text = input(message).strip()
    while text == "":
        print("This cannot be empty. Try again.")
        text = input(message).strip()
    return text

def read_number(message):
    while True:
        try:
            number = float(input(message))
            if number > 0:
                return number
            print("The number must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")

def read_fee(message):
    while True:
        try:
            number = float(input(message))
            if number >= 0:
                return number
            print("The fee cannot be negative.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    center = DeliveryCenter()
    for i in range(1, 4):
        print("\n--- Shipment", i, "---")
        code = read_text("Tracking code: ")
        description = read_text("Description: ")
        weight = read_number("Weight (kg): ")
        fee = read_fee("Delivery fee: ")
        city = read_text("City: ")
        street = read_text("Street: ")
        building = int(read_number("Building number: "))
        address = DeliveryAddress(city, street, building)
        shipment = Shipment(code, description, weight, fee, address)
        if not center.add_shipment(shipment):
            print("Delivery center is full.")
    print("===== All Shipments =====")
    for i in range(3):
        shipment = center[i]
        if shipment is not None:
            shipment.print_shipment()
            print()
    search = read_text("Enter a tracking code to search: ")
    found = None
    for i in range(10):
        shipment = center[i]
        if shipment is not None and shipment.tracking_code == search:
            found = shipment
            break
    if found is not None:
        found.print_shipment()
    else:
        print("Shipment not found.")
    print("\n===== DeliveryAddress Copy Demo =====")
    original = DeliveryAddress("Cairo", "Tahrir Street", 10)
    copy = original
    copy.city = "giza"
    copy.street = "Corniche Road"
    copy.building_number = 99
    print("Original:", original.get_full_address())
    print("Copy    :", copy.get_full_address())
    print("Both show the same data because a class is copied by reference.")
    print("'copy' and 'original' point to the same object.")

main()
