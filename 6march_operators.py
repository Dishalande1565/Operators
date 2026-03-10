#1.ARITHMATIC OPERATORS IN PYTHON
# +,-,*,/,//,%

# +--> addition operator
# print(5+3)  # --> 8

# - --> subtraction operator
# print(5-6)  # --> -1

# * --> multiplication operator
# print(5*3) # --> 15

# /--> division operator IS ALWAYS RETURNS FLOAT VALUE
# print(6/3)  # --> 2.0

# //--> floor division operator IS ALWAYS RETURNS INTEGER VALUE
# print(6//3)  # --> 2
# print(10//3)  # --> 3

# s="instagram"    #itration using for loop
# for i in range(len(s)/2):
#     print(s[i]) 

# %--> modulus operator IS ALWAYS RETURNS REMAINDER VALUE
# print(10%3)  # --> 1
# print(6%2)  # --> 0
# print(7%2)  # --> 1

# find even no. is even or odd.

# num=11
# if num%2==0:
#     print(num,"is even")
# else: 
#     print(num,"is odd")

# Question: can you add two dictionaries in python?
# Yes, we can add two dictionaries in Python using the update() method 
# or the ** operator.

# Using update() method
# dict1 = {'a': 1, 'b': 2}
# dict2 = {'c': 3, 'd': 4}
# dict1.update(dict2)
# print(dict1)  # Output: {'a': 1, 'b': 2, 'c': 3, 'd': 4}


#09/03/2025

# 2. COMPARISON OPERATORS IN PYTHON
# # equality--   ==,!
# # =,>,<,>=,<=

# comparison / relational operators are used to compare two values and
#  return a boolean result (True or False) based on the comparison.
# these operators (along with the logical operators shown below) are
# the ones that "give" a boolean output, meaning their result is either
# True or False which is commonly used in conditions.

# to compare LHS of equation to RHS.

# jay = 21
# viru = 22
# print(jay == viru)  # Output: False
# print(jay != viru)  # Output: True
# print(jay > viru)   # Output: False
# print(jay < viru)   # Output: True
# print(jay >= viru)  # Output: False
# print(jay <= viru)  # Output: True


# num=-10
# if num>0:
#     print(num,"is positive")
# elif num<0:
#     print(num,"is negative")


# #LOGICAL OPERATORS IN PYTHON
# # and, or, not

# 1. AND operator (and): Returns True if both operands are true, otherwise returns False.

# A and B truth table:

# A     B     A and B
# True  True   True
# True  False  False
# False True   False
# False False  False


# example:
# age = 25
# if age >= 18 and age <= 30:
#     print("You are eligible for the program.")
# else:
#     print("You are not eligible for the program.")



# 2. OR operator (or): Returns True if at least one of the operands is true, otherwise returns False.

# A and B truth table:
# A     B     A or B
# True  True   True
# True  False  True
# False True   True
# False False  False

# example:
# age = 25
# if age < 18 or age > 30:
#     print("You are not eligible for the program.")
# else:
#     print("You are eligible for the program.")


     
# 3. NOT operator (not): Returns True if the operand is false, and returns False if the operand is true.
# inversion / complement

# A     not A
# True  False
# False True

# example:

# is_raining = True
# if not is_raining:
#     print("You can go outside.")
# else:
#     print("You should stay indoors.")



# 4.Assignment Operators in Python
# # =,+=,-=,*=,/=,//=,%=,**=

# # = is the basic assignment operator that assigns a value to a variable.
# x = 10  # assigns the value 10 to the variable x

# #composite operators
# # += is the addition assignment operator that adds the right operand to the left operand
# #and assigns the result to the left operand.
# x = 10
# x += 5  # equivalent to x = x + 5, now x is 15
# print(x)  # Output: 15

# Example:
# a=10
# a=a+5
# a+=5
# print(a) # Output: 20


# # -= is the subtraction assignment operator that subtracts the right operand from 
# #the left operand and assigns the result to the left operand.
# x = 10
# x -= 3  # equivalent to x = x - 3, now x is 7
# print(x)  # Output: 7

# # *= is the multiplication assignment operator that multiplies the left operand by 
# #the right operand and assigns the result to the left operand.
# x = 10
# x *= 2  # equivalent to x = x * 2, now x is 20
# print(x)  # Output: 20

# # /= is the division assignment operator that divides the left operand by the right
# # operand and assigns the result to the left operand.
# x = 10
# x /= 4  # equivalent to x = x / 4, now x is 2.5
# print(x)  # Output: 2.5

# # //= is the floor division assignment operator that performs floor division on the left 
# #operand by the right operand and assigns the result to the left operand.
# x = 10
# x //= 3  # equivalent to x = x // 3, now x is 3
# print(x)  # Output: 3

# # %= is the modulus assignment operator that takes the modulus of the left operand by the 
# #right operand and assigns the result to the left operand.
# x = 10
# x %= 3  # equivalent to x = x % 3, now x is 1
# print(x)  # Output: 1

# # **= is the exponentiation assignment operator that raises the left operand to the power
# # of the right operand and assigns the result to the left operand.
# x = 10
# x **= 2  # equivalent to x = x ** 2, now x is 100
# print(x)  # Output: 100



# 5.BITWISE OPERATORS IN PYTHON
# # &,|,^,~,<<,>>

# & (bitwise AND): Compares each bit of the first operand to the corresponding bit of the second operand.
# If both bits are 1, the corresponding result bit is set to 1. Otherwise, it is set to 0.
 
# | (bitwise OR): Compares each bit of the first operand to the corresponding bit of the second operand.
# If at least one of the bits is 1, the corresponding result bit is set to 1. Otherwise, it is set to 0.

# ^ (bitwise XOR): Compares each bit of the first operand to the corresponding bit of the second operand.
# If the bits are different, the corresponding result bit is set to 1. Otherwise, it is set to 0.

# ~ (bitwise NOT): Inverts all the bits of the operand.
# All 0s become 1s and all 1s become 0s.

# << (left shift): Shifts the bits of the first operand to the left by the number
#  of positions specified by the second operand.

# >> (right shift): Shifts the bits of the first operand to the right by the number
#  of positions specified by the second operand.

# print(5&7)  # Output: 5 (binary: 0101 & 0111 = 0101)
# print(5|7)  # Output: 7 (binary: 0101 | 0111 = 0111)
# print(5^7)  # Output: 2 (binary: 0101 ^ 0111 = 0010)
# print(~5)   # Output: -6 (binary: ~0101 = 1010 in two's complement)
# print(5<<1) # Output: 10 (binary: 0101 << 1 = 1010)
# print(5>>1) # Output: 2 (binary: 0101 >> 1 = 0010)

# print (3|5) # Output: 7 (binary: 0011 | 0101 = 0111)
# print (3&5) # Output: 1 (binary: 0011 & 0101 = 0001)
# print (3^5) # Output: 6 (binary: 0011 ^ 0101 = 0110) 



# 6.SPECIAL OPERATORS IN PYTHON
# is, in, not in

# is--> membership operator that checks if two variables refer to the same object in memory.

# print("I" in Instagram)
# print(10 in [1, 2, 3, 4, 5]) # Output: False
# print(10 not in [1, 2, 3, 4, 5]) # Output: True
 
# is--> identity operator that checks if two variables refer to the same object in memory.
# a=123
# b=123
# print(a==b) # Output: True
# print(id(a)== id(b)) # Output: True
# print(id(a)) # Output: 140737488346512
# print(id(b)) # Output: 140737488346512
# print(a is b) # Output: True

# in--> membership operator that checks if a value is present in a sequence (like a list, tuple, or string).

# print("I" in "Instagram") # Output: True
# print(10 in [1, 2, 3, 4, 5]) # Output: False
# print(10 not in [1, 2, 3, 4, 5]) # Output: True



# 7.TERNARY OPERATOR IN PYTHON

# Flow control statement 
# 1.Conditional statement
#      if, else, elif,if-elif-else

#      1.if statement  -  to check half condition
#             sty --->if condition:
#                         block of code

#EXAMPLE
# jay=21
# viru=22
# if jay>viru:
#     print("jay will pay the bill")

#        2.if-else statement  - to check full condition
#             if condition:
#                 body of if 
#             else:
#                 body of else

#EXAMPLE
# jay=21
# viru=22
# if jay>viru:
#     print("jay will pay the bill")
# else:
#     print("viru will pay the bill")
    

       3.if-elif-else statement  - to check multiple condition
            if condition:
                body of if
            elif condition:
                body of elif
            elif condition:
                body of elif
            else:
                body of else

jay=22
viru=22

if jay>viru:
    print("jay will pay the bill")
elif jay<viru:
    print("viru will pay the bill")
else:
    print("TTMM") # Output: TTMM


# 2.Iteration statement
#      for loop, while loop

# 3.Transfer statement
#      break, continue, pass


