import asyncio

async def task():
    print("Start")
    await asyncio.sleep(2)
    print("End")

# asyncio.run(task())


class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def is_adult(self) -> bool:
        if self.age > 18:
            return True
        else:
            return False

    @classmethod
    def create_guest():
        return User("Guest", 0)

@staticmethod
def is_valid_age(age):
    if age > 0:
        return True
    else
        return False

u: User = User("Nasir", 23)
print(u.is_adult())
    
# print(u.name)
# print(u.age)
async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(2)
    print("Data fetched")

asyncio.run(fetch_data())