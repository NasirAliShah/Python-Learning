class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    

u = User("Nasir", 20)
print(u.name)
print(u.age)

class Microwave:
    def __init__(self, brand, power_rating):
        self.brand : str = brand
        self.power_rating: str = power_rating
        self.turned_on: bool = False

    def turn_on(self) -> None:
        if self.turned_on:
            print(f'Microwave ({self.brand}) is already turned on')
        else:
            self.turned_on = True
            print(f'Microwave ({self.brand}) is turned on now') 
    def turn_off(self) -> None:
        if self.turned_on: 
            self.turned_on = False
            print(f'Microwave ({self.brand}) is turned off now')
        else:
            print(f'Microwae ({self.brand}) is already turned off')

    def run(self, seconds:int) -> None:
        if self.turned_on:
            print(f'Microwave ({self.brand}) for ({seconds}) seconds')
        else:
            print(f'A mystical force whispers , Turn on your microwave first...')

    def __add__(self, other):
        return f'{self.brand} + {other.brand}'

    def __mul__(self, other):
        return f'{self.brand} *{other.brand}'
    
    def __str__(self) -> str:
        return f'{self.brand} (Rating {self.power_rating})'



smeg: Microwave = Microwave("smeg",  "B")
print(smeg.brand)
print(smeg.power_rating)
smeg.turn_on()
smeg.run(30)
smeg.turn_off()
smeg.run(10)

bocsh: Microwave = Microwave("bocsh",  "A")

print(smeg+ bocsh)
print(smeg * bocsh)
print(smeg)