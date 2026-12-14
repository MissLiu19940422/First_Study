#封装,第一个，定义一个私有属性，__属性名;第二个；添加两个共有的方法，一个为getter方法，一个为setter方法
# 对象。属性
# 对象.方法
# 接口==API

# class Hero:  #姓名，性别   self指的就是对象本身
#     def __init__(self,name,sex):
#         self.name = name
#         self.sex= sex
#         self.__age = 0  #定义类的时候不想让私有属性直接被对象访问
#     #定义一个共有的方法，用来设置类中的私有属性   set_xxx,约束我的属性值
#     # def set_age(self,age):   0-120
#         if age < 0:
#             print("年龄不能小于0")   #当程序遇到print时，会直接在终端输出，如果
#         else:
#             self.__age = age  #只是做了一个值的设置
#     #定义一个共有的方法，用来获取类中的私有属性   get_xxx：获取到设置的值
#     def get_age(self):
#        return self.__age

   
# lb = Hero("鲁班","男")
# # print(lb.__age)  #对象无法直接访问私有属性，但是可以利用设置和获取共有方法获取。
# # lb.set_age(-10)
# lb.set_age(10)
# print(lb.get_age())

#假设定一个成绩类，score，0 -  100，把score作为一个私有属性，然后利用封装的原理修改和调用这个score



#python中一般使用print（）来输出调试

#封装，在类里面定义了一些私有属性，这些属性不允许对象直接访问或者修改   2 4 6L，就是想设置3  厂家：1-8  
# 本来成绩是0-100


# 但是你输入的参数中小于0或者大于100，那么就会返回一个提示。如果在0-100之间，那么你就正常访问
# class Score:
#    def __init__(self,score):  #keyi shanchu 
#        self.__score = score

#     #设置一个set_xxx方法，用来约束这个属性值
#    def set_score(self,score):
#        if score < 0 or score  > 100:
#            print("输入的参数不合法")
#        else:
#               self.__score = score
#    def get_score(self):
#        return self.__score

# student = Score(100)
# print(student.get_score())
#以上就是当类中封装了私有属性时，可以利用setter和getter方法来设置和获取这个属性值

#修改你年龄

# class Person:
#     def __init__(self,name):
#         self.name = name
#         self.__age = 0
#     def set_age(self,age):
#         if age < 0 or age > 120:
#             print("输入的参数不合法")
#         else:
#             self.__age = age   #类似于通过对象修改类中私有属性的值
#     def get_age(self):
#         return self.__age

# person = Person("小王") 
# person.set_age(10)


class Hero:  #姓名，性别   self指的就是对象本身
    def __init__(self,name,sex):
        self.name = name
        self.sex= sex
        self.__age = 0  #定义类的时候不想让私有属性直接被对象访问
    def skill(self):
        print("技能")

#定义一个射手类，继承hero类
class  Shooter(Hero):
    pass    #这个是一个占位符，如果你还没有想到写什么的时候用，
hy = Shooter("后羿","男")
hy.skill()

#多继承
class Fashi:
    def skill(self):
        print("法师技能")
    def du(self):
        print("毒杀")

class Daye:
    def skill(self):
        print("打野技能")
    def kill(self):
        print("绝杀")

class Hero1(Fashi,Daye):  #多继承
    pass

smy = Hero1()
smy.du()
smy.kill()
smy.skill()  #会调用法师的skill方法

class Hero2(Daye,Fashi):  #多继承
    # pass
    def skill(self):
        print("这是我自己的技能")
        super().skill()
    
daji = Hero2()
daji.skill() #会调用daye的skill方法

#在多继承中，如果有多个父类且父类中有相同的方法，那么子类会调用第一个父类中的那个方案

#重写，如果子类里面与父类有相同的方法，调用的时候，只会调用自己的那个方法
daji.skill()


print("++++++++++++++++++++++++++++++++++++++++++++++")
class Person:
    def say_hello(self):
        print("打招呼！")



class Chinese(Person):  #super() 代表继承父类中的方法或者属性，
    def say_hello(self):
        print("吃了吗？")
        print("-" * 10)
        super().say_hello() 

class Cat:
    def shout(self):
        print("喵喵喵~")
class Dog:
    def shout(self):
        print("汪汪汪！")
def test(obj):
    obj.shout()

cat = Cat()
dog = Dog()
test(cat)
test(dog)  #多态，调用的时候，传入不同的对象，调用不同的shout方法

