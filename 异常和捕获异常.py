#除0错误，被除数不能为0
# print(1/0)#ZeroDivisionError: division by zero

#变量错误，变量未定义
# print(a)#NameError: name 'a' is not defined

#属性错误，调用了类中不存在的属性
# class MyError:
#     def __init__(self,value):
#         self.value = value
# error = MyError(10)
# print(error.age)#AttributeError: 'MyError' object has no attribute 'age'

#语法错误，代码格式错误
# print(1 #SyntaxError: '(' was never closed

#文件错误，文件不存在
# with open("test.txt","r") as f:
#    pass   # FileNotFoundError: [Errno 2] No such file or directory: 'test.txt'

# #索引错误，索引越界
# lists = [1,2,4,5]
# print(lists[5])#IndexError: list index out of range

#类型错误，类型不匹配
# a = 10+"20"
# print(a)  #TypeError: unsupported operand type(s) for +: 'int' and 'str'

#值错误，输入的字符串不能转换成数字 输入的字符串不能转换成数字
# a = int(input("请输入："))
# print(a)  ValueError: invalid literal for int() with base 10: 'buaf'

#关键字错误，原因是字典中没有该关键字
# dict = {"name":"张三","age":18}
# print(dict["sex"]) KeyError: 'sex'


#try--except
# try:
#     a = int(input("请输入第一个值："))
#     b= int(input("请输入第二个值："))
#     print(a/b)
# # except ZeroDivisionError as e:
# #     print("除数不能为0",e)
# # except SyntaxError  as e1:
# #     print("语法错误",e1)
# except Exception as e2:
#     print("未知错误",e2)
# print("程序结束")

# #请使用try--except来改写程序，有关文件是否存在。如果文件存在，输出文件存在，如果文件不存在，输出文件错误，请查询路径
# #穷举可能出现的错误
# try:
#     with open("test.txt","r") as f:
#         pass
# except FileNotFoundError as e:
#     pass
# else:
#     print("文件存在")  #只会在try子句没有发生任何异常时被执行。
# finally:
#     f.close()



#try--except--else--finally
try:
    a = int(input("请输入第一个值："))
    b= int(input("请输入第二个值："))
    print(a/b)
except Exception as e2:
    print("未知错误",e2)
else:
    print("没有异常")
finally:
    print("程序结束")