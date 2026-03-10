
class Bankaccount:

    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"amount deposited : {amount}")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Amount withdrawn : {amount}")
        else:
            print("Insufficient balance")


class Savingsaccount(Bankaccount):

    def __init__(self, account_number, balance, interest_rate):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        print(f"Interest credited : {interest}")
        return interest

class Currentaccount(Bankaccount):

    def __init__(self, account_number, balance, minimum_balance):
        super().__init__(account_number, balance)
        self.minimum_balance = minimum_balance

    def withdraw(self, amount):
        if self.get_balance() - amount >= self.minimum_balance:
            super().withdraw(amount)
        else:
            print("Required balance not in your account")

sa = Savingsaccount("SA100001", 5000, 5)
sa.deposit(1000)
sa.withdraw(2000)
sa.calculate_interest()
print("Balance:", sa.get_balance())

ca = Currentaccount("CA100001", 5000, 1000)
ca.withdraw(3500)
ca.withdraw(1000)
print("Balance:", ca.get_balance())


#######################################################################################################################

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary

class RegularEmployee(Employee):

    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    # Polymorphism (method overriding)
    def calculate_salary(self):
        total = self.salary + self.bonus
        return total

class ContractEmployee(Employee):

    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        total = self.hourly_rate * self.hours_worked
        return total

class Manager(Employee):

    def __init__(self, name, salary, allowance):
        super().__init__(name, salary)
        self.allowance = allowance

    def calculate_salary(self):
        total = self.salary + self.allowance
        return total


emp1 = RegularEmployee("Arun", 30000, 5000)
emp2 = ContractEmployee("Kumar", 200, 120)
emp3 = Manager("Nithya", 50000, 10000)

print("Regular Employee Salary:", emp1.calculate_salary())
print("Contract Employee Salary:", emp2.calculate_salary())
print("Manager Salary:", emp3.calculate_salary())



########################################################################################################################

class Vehicle:

    def __init__(self, model, rental_rate):
        self.model = model
        self.rental_rate = rental_rate


    def calculate_rental(self, days):
        return self.rental_rate * days



class Car(Vehicle):

    def __init__(self, model, rental_rate, seats):
        super().__init__(model, rental_rate)
        self.seats = seats

    def calculate_rental(self, days):
        return self.rental_rate * days

class Bike(Vehicle):

    def __init__(self, model, rental_rate, engine_cc):
        super().__init__(model, rental_rate)
        self.engine_cc = engine_cc

    def calculate_rental(self, days):
        return self.rental_rate * days

class Truck(Vehicle):

    def __init__(self, model, rental_rate, load_capacity):
        super().__init__(model, rental_rate)
        self.load_capacity = load_capacity

    def calculate_rental(self, days):
        return self.rental_rate * days



car = Car("Toyota", 1000, 5)
bike = Bike("Yamaha", 300, 150)
truck = Truck("Tata", 2000, "5 Tons")


days = 3

print("Car Rental Cost:", car.calculate_rental(days))
print("Bike Rental Cost:", bike.calculate_rental(days))
print("Truck Rental Cost:", truck.calculate_rental(days))

