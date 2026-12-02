class Engine:

    def __init__(self,engine_type,hp):
        self.__engine_type = engine_type
        self.__hp = hp

    def get_engine(self):
        return self.__engine_type

    def get_hp(self):
        return self.__hp


class Car:

    def __init__(self,brand,model,engine_type,hp):
        self.__brand = brand
        self.__model = model
        
        # COMPOSITION: Engine is created inside Car constructor
        self.__engine = Engine(engine_type,hp)

    def get_car_details(self):
        print(f"Car name is {self.__brand} and Model is {self.__model}")

    def get_engine_details(self):
        print(f"Engine Type is {self.__engine.get_engine()} and Hourse Power is {self.__engine.get_hp()}")


c = Car("Kia",2027,"Petrol",2000)

c.get_car_details()
c.get_engine_details()