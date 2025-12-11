class Car:
    _instance = None     # class-level variable

    def __new__(cls, name):
        if cls._instance is None:
            print("Creating new Car object")
            cls._instance = super(Car, cls).__new__(cls)
            cls._instance.name = name
        return cls._instance

c1 = Car("BMW")
c2 = Car("Audi")

print(c1.name)    # BMW
print(c2.name)    # BMW
print(c1 is c2)   # True ✅
