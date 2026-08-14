class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age


    def self(self):
        print(f'{self.name} is now sitting.')

    def roll_over(self):
        print(f'{self.name} is rolling over.')

my_dog = Dog("Wahaha",18)

print(f"My dog's name is {my_dog.name}.")
print(f"My dog's age is {my_dog.age}.")

my_dog.self()
#干啥
