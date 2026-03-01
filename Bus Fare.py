class Vehicle(object):
    def __init__(self, amount, typeOfTicket):
        self.amount = amount
        self.typeOfTicket = typeOfTicket
    
    print("Welcome to Bus Fare app")

    def Display(self):
        if self.typeOfTicket == 1:
            self.typeOfTicket == "One way"
            print(f"one ticket is {self.amount} and you choose {self.typeOfTicket} ticket.")
            print(f"The cost of the tickets are {self.amount}")
        elif self.typeOfTicket == 2:
            self.typeOfTicket == "Two way"
            print(f"one ticket is {self.amount} and you choose {self.typeOfTicket} tickets.")
            print(f"The cost of the tickets are {self.amount * 2}")

class Bus(Vehicle):
    def __init__(self, amount, typeOfTicket, name, age):
        self.name = name
        self.age = age

        Vehicle.__init__(self, amount, typeOfTicket)

b = int(input("Enter a number:\n1. "))
a = Bus(15, 2, "Rahul", 50)
a.Display()