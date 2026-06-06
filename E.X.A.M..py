class Human:
    def __init__(self, name):
        self.name = name
        self.money = 100
    def spend_money(self, amount):
        if self.money >= amount:
            self.money -= amount
            print(f"{self.name} spent ${amount}")
        else:
            print(f"{self.name} doesn't have enough money")
    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Money: ${self.money}")

class Worker(Human):
    def __init__(self, name, job, salary):
        super().__init__(name)
        self.job = job
        self.salary = salary
    def work(self):
        self.money += self.salary
        print(f"{self.name} worked as {self.job} and earned ${self.salary}")
    def show_info(self):
        super().show_info()
        print(f"Job: {self.job}")
        print(f"Salary: ${self.salary}")

class Student(Human):
    def __init__(self, name, university):
        super().__init__(name)
        self.university = university
    def study(self):
        print(f"{self.name} studied at {self.university}")
    def pay_for_course(self, price):
        self.spend_money(price)
    def show_info(self):
        super().show_info()
        print(f"University: {self.university}")

john = Worker("John", "Programmer", 300)
kate = Student("Kate", "Oxford")

john.work()
john.work()
john.spend_money(150)

print()

kate.study()
kate.pay_for_course(50)

print("\n--- WORKER INFO ---")
john.show_info()

print("\n--- STUDENT INFO ---")
kate.show_info()



