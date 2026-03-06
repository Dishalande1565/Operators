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