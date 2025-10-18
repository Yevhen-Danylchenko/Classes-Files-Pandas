from MyClassPeople import People

people = [
    People("Yevhen", "Danylchenko", 25, "", "+380123456789"),
    People("Anna", "Kovalenko", 30, "", "+380987654321"),
    People("Oleh", "Shevchenko", 28, "", "+380501234567"),
    People("Iryna", "Melnyk", 22, "", "+380671112233"),
    People("Dmytro", "Bondarenko", 35, "", "+380931234567"),
    People("Olha", "Kravchenko", 24, "", "+380631112233"),
    People("Taras", "Savchenko", 31, "", "+380671234567"),
    People("Sofiia", "Moroz", 27, "", "+380991112233"),
    People("Ivan", "Tkachenko", 29, "", "+380661234567"),
    People("Maksym", "Zhuk", 33, "", "+380681234567"),
    People("Alina", "Kovalchuk", 26, "", "+380931112233"),
    People("Bohdan", "Petrenko", 38, "", "+380501112233"),
    People("Yulia", "Bondar", 21, "", "+380721234567"),
    People("Andrii", "Shevchuk", 36, "", "+380441234567"),
    People("Viktoriia", "Ivanenko", 23, "", "+380731112233")
]

for person in people:
    person.randomCity()