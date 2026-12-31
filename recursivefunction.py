'''
# to show numbers upto n:
def show(n):
    if n==0:
        return              #dont use break as it will break the whole program 
                            #break is used in loops only
    print(n)
    # print("a")
    show(n-1)
    print("b")
show(5)
'''
'''
# finding factorial of a number using recursion
num=int(input("Enter a number to find factorial: "))
def fact(num):
    if(num==1 or num==0):
        return 1
    else:
        return num*fact(num-1)
a= fact(num)
print("Factorial= ",a)
'''