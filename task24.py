
from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start():
        pass

    @abstractmethod
    def stop():
        pass
    
    @abstractmethod
    def  fuel_type():
        pass

class car(vehicle):
    
    def start(self):
        print('car started')

    def stop(self):
        pass

    
    def fuel_type(self):
        print('petrol car')

class bike(vehicle):
    
    def start(self):
        print('bike started')

    def stop(self):
        pass

    
    def fuel_type(self):
        print('petrol car')


class Testa(vehicle):
    
    def start(self):
        print('Tesla started')

    def stop(self):
        pass

    
    def fuel_type(self):
        print('electric car')


T=Testa()
T.start()
T.fuel_type()

b=bike()
b.start()
b.fuel_type()

c=car()
c.start()
c.fuel_type()

