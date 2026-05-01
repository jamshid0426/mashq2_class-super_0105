# 11
class Shape:
    def __init__(self, name, color, brother):
        self.name = name
        self.color = color
        self.brother = brother

    def area(self):
        print("Aniqlanmagan")

class Circle(Shape):
    def __init__(self, name, color, brother, radius, diameter):
        super().__init__(name, color, brother)
        self.radius = radius
        self.diameter = diameter

    def area(self):
        super().area()
        print(f"pr2 hisoblaydi: {3.13 * 3.13 == self.radius}")

c1 = Circle("Jamshid", 2, "Azamat", 3, 10)
c1.area()

# 12
class Worker:
    def __init__(self, name, salary, company):
        self.name= name
        self.salary = salary
        self.company = company

    def work(self):
        print(f"{self.name} ishlamoqda")

class Programmer(Worker):
    def __init__(self, name, salary, company, language, level):
        super().__init__(name, salary, company)
        self.language = language
        self.level = level

    def work(self):
        super().work()
        print(f"til: {self.language}, daraja: {self.level}")

p1 = Programmer("Jamshid", "Pro", "dkj", "Ozbek", "2-level")
p1.work()

# 13
class Appliance:
    def __init__(self, brand, power, voltage):
        self.brand = brand
        self.power = power
        self.voltage = voltage

    def start(self):
        print(f"{self.brand}, ishga tushdi")

class WashingMachine(Appliance):
    def __init__(self, brand, power, voltage, capacity, mode):
        super().__init__(brand, power, voltage)
        self.capacity = capacity
        self.mode = mode

    def start(self):
        super().start()
        print(f"capacity: {self.capacity}, va mode: {self.mode}")

w1 = WashingMachine("LJG", "HARD", 12, "good", 2)
w1.start()

# 14
class Game:
    def __init__(self, title, genre, size):
        self.title = title
        self.genre = genre
        self.size = size

    def play(self):
        print(f"{self.title}, boshlandi!")

class OnlineGame(Game):
    def __init__(self, title, genre, size, server, players):
        super().__init__(title, genre, size)
        self.server = server
        self.players = players

    def play(self):
        super().play()
        print(f"server: {self.server}, va players: {self.players}")

o1 = OnlineGame("Pubg", "kd", "dlkw", "Online", 100)
o1.play()

# 15
class Account:
    def __init__(self, owner, balance, currency):
        self.owner = owner
        self.balance = balance
        self.currency = currency

    def deposit(self):
        print("balans oshdi")

class BankAccount(Account):
    def __init__(self, owner, balance, currency, account_type, bank_name):
        super().__init__(owner, balance, currency)
        self.account_type = account_type
        self.bank_name = bank_name

    def deposit(self):
        super().deposit()
        print(f"account_type: {self.account_type}")

b1 = BankAccount("adf", 1200, "slkd", "GOOD", "Jemfur")
b1.deposit()

# 16
class Food:
    def __init__(self, name, calories, weight):
        self.name = name
        self.calories = calories
        self.weight = weight

    def prepare(self):
        print("tayyorlanmoqda")


class FastFood(Food):
    def __init__(self, name, calories, weight, price, time):
        super().__init__(name, calories, weight)
        self.price = price
        self.time = time

    def prepare(self):  # override
        print("ota metodni chaqiradi")
        super().prepare()
        print("tez tayyor bo‘lishini chiqaradi")

    def serve(self):
        print("narx chiqaradi")

f1 = FastFood("Jamshid", "kdj", "alkd", 200, "13:43")
f1.serve()

# 17
class Media:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def play(self):
        print(f"{self.title} ijro etilmoqda")

class Video(Media):
    def __init__(self, title, author, year, duration, quality):
        super().__init__(title, author, year)
        self.duration = duration
        self.quality = quality

    def play(self):
        super().play()
        print(f"duration: {self.duration}, quality: {self.quality}")

v1 = Video("Garry Potter", "dl", 1967, "djk", "dk")
v1.play()

# 18
class Building:
    def __init__(self, floors, area, location):
        self.floors = floors
        self.area = area
        self.location = location

    def build(self):
        print(f"{self.floors} qavatli bino qurilmoqda")


class House(Building):
    def __init__(self, floors, area, location, rooms, price):
        super().__init__(floors, area, location)
        self.rooms = rooms
        self.price = price

    def build(self):
        super().build()
        print(f"{self.rooms} xonali uy qurildi")

    def show_price(self):
        print(f"Narxi: {self.price} so'm")


# Test
h1 = House(2, 150, "Toshkent", 5, 450000000)
h1.build()
h1.show_price()

# 19
class Product:
    def __init__(self, name, price, brand):
        self.name = name
        self.price = price
        self.brand = brand


class Laptop(Product):
    def __init__(self, name, price, brand, ram, cpu, storage):
        super().__init__(name, price, brand)
        self.ram = ram
        self.cpu = cpu
        self.storage = storage

    def show_info(self):
        print(f"Laptop: {self.name}")
        print(f"Brand: {self.brand}")
        print(f"RAM: {self.ram} GB")
        print(f"CPU: {self.cpu}")
        print(f"Storage: {self.storage} GB")
        print(f"Narxi: {self.price} so'm")


l1 = Laptop("MacBook Pro", 25000000, "Apple", 16, "M3 Pro", 512)
l1.show_info()
