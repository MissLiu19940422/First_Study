#定义一个类，“人”，拥有两个属性，一个是name，一个是age，name的值是刘静，age的值是32,；同时拥有两种方法，
#一种方法是play，一种方法是eat
# class Person:  
#     name = "刘静"
#     age = 32
#     def play(self):
#         print("她喜欢打篮球")
#     def eat():
#         print("她不能吃辣的")
# lj = Person()  #创建了一个对象叫lj
# print(lj.age)  #使用对象调用属性
# lj.play() #使用对象调用方法
# print(Person.age)
# Person.eat()
# Person.name = "小王"
# print(lj.name)


# lj.age = 33
# print(lj.age)

# class Car:
    # def drive(self):
    #     self.wheels = 4                     # 定义实例属性
# car = Car()
# car.drive()
# print(car.wheels)      # 通过对象访问实例属性
# print(Car.wheels)     # 通过类访问实例属性
class Car:
    __color = "红色"              # 定义私有类属性
    def drive(self):
        self.__wheels = 4         # 定义私有实例属性
    def describe_info(self):
        print(self.__color)        # 在类内部访问私有类属性
        print(self.__wheels)     # 在类内部访问私有实例属性
car = Car()
car.drive()
car.describe_info()