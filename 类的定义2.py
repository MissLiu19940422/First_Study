#类包含两大类，一个叫做属性，一般是名词，比如颜色、尺寸、大写等。一般的变量
# 第二个叫做方法（行为），比如，吃，喝，玩，一般是动词，函数

# 属性name，age，height，weight，sex，is_married
#函数：def 方法

#Python中使用关键字class定义一个类，基本语法
# class  类名:
#     属性 = 属性值
#     def 方法名(self):  #第一个参数必须是self，表示该方法所属的对象
#         pass  #一般用来描述这个方法做什么
# （大驼峰命名法） class Person:
# class My_Age:

#类的实例化：创建对象
#格式  对象名 = 类名()  

#访问属性或者是调用方法一般格式如下：
# 对象名.属性名
# 对象名.方法名()

#举例,创建一个"Person"类,人有属性（姓名，身高，年龄；)，方法有（吃，喝）
#定义
class Person: #定义了人类。父类
    name = "小王"
    height ="175cm"
    age = 18
    #以上就是定义了人的属性，这些都叫做类属性
    def eat(self):
        self.weiht = "60kg"#定义一个实例属性
        print("吃吃吃")
        print(self.age)  #输出实例对象的属性
    def drink(self):
        print("喝喝喝")
#实例化
lj = Person() #表示的意思是创建了一个对象lj，他属于人类
#访问属性
print(lj.name)  #通过对象访问属性，格式对象名.属性性
#访问方法
# lj.eat() #通过对象访问属性

#类属性是类和对象所共有的属性，他可以被类访问，也可以被类实例化的所有对象访问
xhs = Person()#可以被类实例化的所有对象访问
xhs.drink()

#如果采用类访问类属性，格式如下：类名.属性名
print(Person.name)  #小王

#类属性可以通过类或者对象访问，但是只能通过类进行修改
lj.name = "小刘"  #这个虽然将name改成了小刘，但是并不是修改类属性中的name
print(lj.name)  #小刘
print(Person.name)  #小王

#通过类修改类属性name，将其改为小李
Person.name = "小李"
print(Person.name)  #小李
print(lj.name)  #小刘

#访问实例对象，注意，实例是跟对象有关
#可以通过self.属性名 = 属性值
#实例属性通常定义在类的构造方法中

#需求，如何访问Person中的实例属性值，实例属性只能通过对象进行访问，不能使用类访问实例属性
lj.eat()#打开这个大门
print(lj.weiht)

# print(Person.weight)
# lj.weiht = "70kg"
# print(lj.weiht)

# #可以动态添加实例属性,如果在类的外面增加一个实例属性，哪个对象增加的，意味着只能那个对象访问
# lj.sex = "男"
# print(lj.sex)
# xhs.eat()
# print(xhs.weiht)
# print(xhs.sex)


#需求，定义一个狗类，属性：颜色、年龄、性别，方法：吃、喝、玩；创建一个对象，根据对象，增加特有属性，并且调用狗类的部分属性和方法，然后修改属性值

class Dog:
    #属于类属性，类和对象都能调用
    color = "黑色"
    age = 2
    sex = "公"
    __salary = 1000  #私有属性,在类的外部，不管是对象还是类，都是不能直接调用,但是可以在类的内部直接调用，比如89行
    def eat(self):
        self.size = "小"
        print(self.__salary)
        print("吃骨头")
    def drink(self):  # 定义一个drink方法，使用self作为参数，表示实例方法
        print("喝清水")   # 打印"喝清水"字符串，表示喝水的行为
    @classmethod   #类方法，cls，可以通过cls.属性 = 属性值在内部对属性进行修改
    def play(cls):
        cls.color = "灰色"
        print("玩球")
    @staticmethod #静态，不需要任何参数，在内部可以通过类.方法进行调用
    def sleep():
        print("睡觉")
#实例化
bomei = Dog()  #创建了一个对象，对象叫做bomei
# print(bomei.__salary)
# print(Dog.__salary)
bomei.eat()
Dog.play()
#访问属性
# print(bomei.color)
# bomei.eat()

# #创建对象的自己的属性，这种就叫做实例属性
# bomei.color = "白色"  #
# Dog.color = "灰色"
# bomei.name = "博美"
# taidi = Dog()

# print(taidi.color)

#方法，按照定义可以分为实例方法、类方法和静态方法

#实例方法，定义在类内部，第一个参数必须是self，表示该方法所属的对象，实例方法可以访问类属性和实例属性，实例方法智能通过对象调用

#类方法是定义在类内部，第一个参数必须cls，要用一个装饰器@classmethod来修饰。既可以通过类也可以通过对象调用
Dog.play()
bomei.play()
#静态方法，定义在类内部，采用装饰器@staticmethod修饰，可以不用任何参数，既可以通过类也可以通过对象调用
print("###################")
Dog.sleep()
bomei.sleep()
print("###################")
#构造方法  ******，以下单奶茶为例，下单柠檬水、下单了奶茶啵啵-----》商家，出一个小票：用户昵称：、下单时间，下单种类，备注
#__init__()方法，在创建对象的时候，对对象进行初始化操作。

#构造方法按照参数的有无，分为有参构造，无参构造
class Order:
    #构造一个无参的构造方法，这个方法给他初始值，很不推荐使用
    # def __init__(self):
    #     self.name = "小王"
    #     self.time = "2022-10-10"
    #构造一个有参的构造方法
    def __init__(self,name,time,kind,words):
        self.name = name
        self.time = time
        self.kind = kind
        self.words = words
    def show(self):
        print("你的昵称是:",self.name)
        print("下单时间是:",self.time)
        print("下单种类是:",self.kind)
        print("备注是:",self.words)


#实例化对象
user = Order("张三","2022-10-10", "柠檬水","去冰")
user.show()













    