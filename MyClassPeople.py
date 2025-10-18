import random

class People:
    def __init__(self, name, lastName, age, city, phone):
        self.name = name
        self.lastName = lastName
        self.age = age
        self.city = city
        self.phone = phone

    def randomCity(self):
        cities = ["Kyiv", "Lviv", "Odesa", "Kharkiv", "Dnipro", "Zaporizhzhia", "Vinnytsia", "Bila Tserkva", "Boyarka", "Tarasivka"]
        self.city = random.choice(cities)

    def showInfo(self):
        return {
            "Name": self.name,
            "Last name": self.lastName,
            "Age" : self.age,
            "City": self.city,
            "Phone": self.phone
        }




