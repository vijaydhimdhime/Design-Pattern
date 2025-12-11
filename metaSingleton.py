

class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Database(metaclass=SingletonMeta):
    def __init__(self, host, port):
        self.host = host
        self.port = port


# First call — object gets created
d1 = Database("localhost", 5432)

# Second call — no new object, instance is reused
d2 = Database("newhost", 9999)

print(d1 is d2)                # True
print(d1.host, d1.port)        # localhost 5432
print(d2.host, d2.port)