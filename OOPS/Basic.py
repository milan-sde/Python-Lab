class Dog:
    species="Labrador"
    color="black"

    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def printDetails(self):
        print("Dog Name : ", self.name)
        print("Dog Age : ", self.age)
        print("Dog color : ",self.color)
        print("Dog species : ",self.species)

name = input("Enter you doggy's name : ")
age = int(input("Enter the age of you dog : "))

dog = Dog(name,age)
dog.printDetails()

# print(dog.name)
# print(dog.age)