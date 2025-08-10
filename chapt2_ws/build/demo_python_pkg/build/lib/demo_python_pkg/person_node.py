class Personnode():
    def __init__(self, name:str, age:int) -> None:
        print('Person ist initialized')
        self.age = age
        self.name = name
    def eat(self,food_name : str):
        print(f'name {self.name},age {self.age},eating {food_name}')
def main():
    node = Personnode('hansen',27)
    node.eat('burger')