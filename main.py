class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        self.__trackingCode = trackingCode
        self.set_description(description)
        self.set_weight(weight)
        if deliveryFee > 0:
            self.__deliveryFee = deliveryFee
        else:
            self.__deliveryFee = 0
        self.__destination = destination

    def get_tracking_code(self):
        return self.__trackingCode

    def get_description(self):
        return self.__description

    def set_description(self, value):
        if value != "" and value.strip() != "":
            self.__description = value
        else:
            print("Invalid description")
            self.__description = "Unknown"

    def get_weight(self):
        return self.__weight

    def set_weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            print("Invalid weight")
            self.__weight = 1.0

    def get_delivery_fee(self):
        return self.__deliveryFee

    def get_destination(self):
        return self.__destination

    def set_destination(self, value):
        self.__destination = value

    def get_estimated_cost(self):
        return self.__deliveryFee + (self.__weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.__deliveryFee = newFee
        else:
            print("Invalid fee")

    def PrintShipment(self):
        print("Tracking Code:", self.get_tracking_code())
        print("Description :", self.get_description())
        print("Weight      :", self.get_weight(), "KG")
        print("Delivery Fee:", self.get_delivery_fee(), "EGP")
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")
        print("Destination :", self.get_destination().GetFullAddress())


class StandardShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)

    def PrintShipment(self):
        print("Standard Shipment")
        super().PrintShipment()


class ExpressShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination, extraFee):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)
        self.set_extra_fee(extraFee)

    def get_extra_fee(self):
        return self.__extraFee

    def set_extra_fee(self, value):
        if value >= 0:
            self.__extraFee = value
        else:
            print("Invalid extra fee")
            self.__extraFee = 0

    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.get_extra_fee()

    def PrintShipment(self):
        print("Express Shipment")
        print("Tracking Code:", self.get_tracking_code())
        print("Description :", self.get_description())
        print("Weight      :", self.get_weight(), "KG")
        print("Delivery Fee:", self.get_delivery_fee(), "EGP")
        print("Extra Fee   :", self.get_extra_fee(), "EGP")
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")
        print("Destination :", self.get_destination().GetFullAddress())


class InternationalShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination, destinationCountry, customsFee):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)
        self.set_destination_country(destinationCountry)
        self.set_customs_fee(customsFee)

    def get_destination_country(self):
        return self.__destinationCountry

    def set_destination_country(self, value):
        if value != "" and value.strip() != "":
            self.__destinationCountry = value
        else:
            print("Invalid destination country")
            self.__destinationCountry = "Unknown"

    def get_customs_fee(self):
        return self.__customsFee

    def set_customs_fee(self, value):
        if value >= 0:
            self.__customsFee = value
        else:
            print("Invalid customs fee")
            self.__customsFee = 0

    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.get_customs_fee()

    def PrintShipment(self):
        print("International Shipment")
        print("Tracking Code:", self.get_tracking_code())
        print("Description :", self.get_description())
        print("Weight      :", self.get_weight(), "KG")
        print("Delivery Fee:", self.get_delivery_fee(), "EGP")
        print("Destination Country:", self.get_destination_country())
        print("Customs Fee :", self.get_customs_fee(), "EGP")
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")
        print("Destination :", self.get_destination().GetFullAddress())


class DeliveryCenter:
    def __init__(self, centerName):
        self.set_center_name(centerName)
        self.__shipments = []
        self.__capacity = 20

    def get_center_name(self):
        return self.__centerName

    def set_center_name(self, value):
        if value != "" and value.strip() != "":
            self.__centerName = value
        else:
            print("Invalid center name")
            self.__centerName = "Default Center"

    def AddShipment(self, shipment):
        if len(self.__shipments) < self.__capacity:
            self.__shipments.append(shipment)
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full.")

    def RemoveShipment(self, trackingCode):
        for shipment in self.__shipments:
            if shipment.get_tracking_code() == trackingCode:
                self.__shipments.remove(shipment)
                return True
        return False

    def PrintAllShipments(self):
        print("Delivery Center", self.get_center_name())
        for shipment in self.__shipments:
            shipment.PrintShipment()

    def __getitem__(self, index):
        if type(index) == int:
            if 0 <= index < len(self.__shipments):
                return self.__shipments[index]
            return None
        elif type(index) == str:
            for shipment in self.__shipments:
                if shipment.get_tracking_code() == index:
                    return shipment
            return None
        return None


addr1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
addr2 = DeliveryAddress("Alexandria", "Corniche Road", 42)
addr3 = DeliveryAddress("Dubai", "Sheikh Zayed Road", 108)

s1 = StandardShipment("TRK101", "Books and Stationery", 3.0, 50.0, addr1)
s2 = ExpressShipment("TRK102", "Laptop", 2.5, 80.0, addr2, 40.0)
s3 = InternationalShipment("TRK103", "Electronics Components", 4.0, 150.0, addr3, "UAE", 120.0)

center = DeliveryCenter("Cairo Main Hub")
center.AddShipment(s1)
center.AddShipment(s2)
center.AddShipment(s3)

print("-----------------------------")
center.PrintAllShipments()

print("-----------------------------")
found = center["TRK102"]
if found != None:
    print("Found by Tracking Code:")
    found.PrintShipment()

print("-----------------------------")
s1.UpdateDeliveryFee(65.0)
print("Updated Standard Shipment Cost:", s1.get_estimated_cost(), "EGP")

print("-----------------------------")
removed = center.RemoveShipment("TRK101")
print("Removed TRK101:", removed)
center.PrintAllShipments()

print("-----------------------------")
invalid_exp = ExpressShipment("TRK104", "", -5, 50.0, addr1, -10)
invalid_intl = InternationalShipment("TRK105", "Documents", 1.0, 100.0, addr3, "", -20)