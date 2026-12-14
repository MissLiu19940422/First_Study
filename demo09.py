#循环三要素：循环变量、结束条件，循环变量更新 for(int i;i<=10;i++)
# while 循环条件：
#        代码块
#阶乘  5*4*3*2*1  定义一个循环变量i = 1，用来存值的变化，
#输入n  结束条件 1~n  i>n  i<=n
# n = int(input("请输入你要求的阶乘！"))
# i = 1  #循环变量初始值
# fact = 1  #用来存储累积
# while i<=n:
#     fact = fact * i #fact *= i
#     i += 1 #i = i + 1
# print(fact)
#
# #使用while这个条件循环求1-100的和
# n = 100
# i = 1  #循环变量初始值
# sum = 0  #用来存储累和
# while i<=n:
#     sum = sum + i #fact *= i
#     i += 1 #i = i + 1
# print(sum)
#while循环与if的嵌套使用，
#案例：猜数字，
#要猜的数字为66
# 1、从键盘中输入一个数字，比如输入10，输出“猜错了，比要猜的数字小，请重新输入”
# 2、重新输入一个值，比如输入89，“猜错了，比要猜的数字小，请重新输入”，以此往复，直到输入的值
#和要猜的值相等，程序结束,"bingo,答对了"
answer = 66
num = int(input("请输入一个数字！"))
while num != answer:
    if  num > answer:
          print("猜错了，输入的值大了")
    else:
        print("“猜错了，输入的值小了”")
    num = int(input("请输入一个数字！"))
else:
         print("bing！ 答对了")