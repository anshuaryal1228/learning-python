'''
"function to print length of a list"
li=[1,2,3,4,5]
def ret_list(numbers):
    print(len(numbers))

ret_list(li)'''

'''
"To print elements of a list in a single line"
li=[1, 2, 3, 4, 5]
def print_elements(numbers):
    for element in numbers:
        print(element, end=" ")
    # print()  # Print a newline after all elements are printed once

print_elements(li)
print_elements(li)
'''
'''
# to find the factorial of a number
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result = result * i

    print(f"Factorial is {result}")

num = int(input("Enter a number: "))
factorial(num)
'''

'''# to convert inr into npr
def convert(amt):
    amt=amt*1.6
    print("The amount in NPR is: ", amt)
amount=int(input("Enter the total amount of money in INR: "))
convert(amount)
'''

'''# to find odd or even

def odd_even(num):
    if num%2==0:
        print(num," is even.")
    else:
        print(num," is odd.")

num=int(input("Enter any number: "))
odd_even(num)'''