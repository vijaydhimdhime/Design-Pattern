from abc import ABC, abstractmethod

# ------- Abstract Products -------
class Chair(ABC):
    @abstractmethod
    def sit(self):
        pass

class Sofa(ABC):
    @abstractmethod
    def sleep(self):
        pass
# ------- Modern Furniture -------
class ModernChair(Chair):
    def sit(self):
        return "Sitting on Modern Chair"

class ModernSofa(Sofa):
    def sleep(self):
        return "Sleeping on Modern Sofa"


# ------- Victorian Furniture -------
class VictorianChair(Chair):
    def sit(self):
        return "Sitting on Victorian Chair"

class VictorianSofa(Sofa):
    def sleep(self):
        return "Sleeping on Victorian Sofa"
# ------- Abstract Factory -------
class FurnitureFactory(ABC):

    @abstractmethod
    def create_chair(self):
        pass

    @abstractmethod
    def create_sofa(self):
        pass
# ------- Modern Factory -------
class ModernFurnitureFactory(FurnitureFactory):
    def create_chair(self):
        return ModernChair()

    def create_sofa(self):
        return ModernSofa()


# ------- Victorian Factory -------
class VictorianFurnitureFactory(FurnitureFactory):
    def create_chair(self):
        return VictorianChair()

    def create_sofa(self):
        return VictorianSofa()
def client(factory: FurnitureFactory):
    chair = factory.create_chair()
    sofa = factory.create_sofa()

    print(chair.sit())
    print(sofa.sleep())


# Using Modern Factory
client(ModernFurnitureFactory())

# Using Victorian Factory
client(VictorianFurnitureFactory())

#
# from abc import ABC, abstractmethod
# import logging
# import pdb   # interactive debugger (optional)
#
# # configure logging
# logging.basicConfig(level=logging.DEBUG, format='%(levelname)s:%(message)s')
#
# # ------- Abstract Products -------
# class Chair(ABC):
#     @abstractmethod
#     def sit(self):
#         pass
#
# class Sofa(ABC):
#     @abstractmethod
#     def sleep(self):
#         pass
#
# # ------- Modern Furniture -------
# class ModernChair(Chair):
#     def sit(self):
#         return "Sitting on Modern Chair"
#
# class ModernSofa(Sofa):
#     def sleep(self):
#         return "Sleeping on Modern Sofa"
#
# # ------- Victorian Furniture -------
# class VictorianChair(Chair):
#     def sit(self):
#         return "Sitting on Victorian Chair"
#
# class VictorianSofa(Sofa):
#     def sleep(self):
#         return "Sleeping on Victorian Sofa"
#
# # ------- Abstract Factory -------
# class FurnitureFactory(ABC):
#     @abstractmethod
#     def create_chair(self):
#         pass
#
#     @abstractmethod
#     def create_sofa(self):
#         pass
#
# # ------- Modern Factory -------
# class ModernFurnitureFactory(FurnitureFactory):
#     def create_chair(self):
#         obj = ModernChair()
#         logging.debug(f"ModernFurnitureFactory.create_chair -> {obj!r}")
#         return obj
#
#     def create_sofa(self):
#         obj = ModernSofa()
#         logging.debug(f"ModernFurnitureFactory.create_sofa -> {obj!r}")
#         return obj
#
# # ------- Victorian Factory -------
# class VictorianFurnitureFactory(FurnitureFactory):
#     def create_chair(self):
#         obj = VictorianChair()
#         logging.debug(f"VictorianFurnitureFactory.create_chair -> {obj!r}")
#         return obj
#
#     def create_sofa(self):
#         obj = VictorianSofa()
#         logging.debug(f"VictorianFurnitureFactory.create_sofa -> {obj!r}")
#         return obj
#
# def client(factory: FurnitureFactory):
#     logging.info(f"client called with factory: {factory.__class__.__name__}")
#
#     # optional: drop to interactive debugger here
#     # pdb.set_trace()
#
#     # 1) create objects
#     chair = factory.create_chair()
#     sofa = factory.create_sofa()
#
#     # 2) checks
#     assert chair is not None, "create_chair returned None"
#     assert sofa is not None, "create_sofa returned None"
#
#     # type checks (isinstance)
#     logging.debug(f"chair type: {type(chair)}; sofa type: {type(sofa)}")
#     logging.debug(f"chair is Chair subclass? {isinstance(chair, Chair)}")
#     logging.debug(f"sofa is Sofa subclass? {isinstance(sofa, Sofa)}")
#
#     # method existence / callability
#     if not hasattr(chair, 'sit') or not callable(getattr(chair, 'sit')):
#         raise TypeError("chair does not implement sit()")
#     if not hasattr(sofa, 'sleep') or not callable(getattr(sofa, 'sleep')):
#         raise TypeError("sofa does not implement sleep()")
#
#     # 3) call methods with try/except
#     try:
#         chair_result = chair.sit()
#         logging.info(f"chair.sit() returned: {chair_result!r} (type {type(chair_result)})")
#     except Exception as e:
#         logging.exception("Error calling chair.sit()")
#         raise
#
#     try:
#         sofa_result = sofa.sleep()
#         logging.info(f"sofa.sleep() returned: {sofa_result!r} (type {type(sofa_result)})")
#     except Exception as e:
#         logging.exception("Error calling sofa.sleep()")
#         raise
#
#     # final prints (or return)
#     print(chair_result)
#     print(sofa_result)
#
#
# if __name__ == "__main__":
#     # top-level guarded execution so running as module is safe
#     try:
#         client(ModernFurnitureFactory())
#         client(VictorianFurnitureFactory())
#     except Exception:
#         logging.exception("Unhandled exception during execution")
