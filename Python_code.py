# name = input ("enter your name :")
# age = input ("enter your age :")

# print ("hello", name, "you are", age, "year old")

# # take two number as input from the user and print their sum difference product and quotient 

# num1 = int (input ("enter the first number:"))
# num2 = int (input ("enter the second number: "))

# product = num1 * num2 
# difference = num1 - num2 
# quotient = num1 / num2 

# print ("product", product)
# print ("difference", difference)
# print ("quotient", quotient)

# ask the user to enter two intergers and one float. convert them all to floats and print their average 

# num1 = int (input ("enter the first interger: "))
# num2  = int (input ("enter the second interger: "))
# num3 = float (input("enter the float number here: "))

# num1 = float (num1)
# num2 = float (num2)
# num3 = float (num3)

# average = (num1 + num2 + num3 ) / 3 
# print ("the average of these three number is given",average)

# the user enter the string containing a number (e.g, "45") convert it to 
# as integer 
# a float 
# a string agian 


# print all three values with their types 
# num_str = input ("enter the number (e.g '45') :")

# # convert into integers 
# num_int = int (num_str)

# # Convert into  floating 
# num_float = float (num_str)

# # convert agian into string 
# num_again_string = str(num_str)


# print ("AS integer value :", num_int, "| type" , type (num_int))

# print ("As Floating value :", num_float, "|type", type (num_float))

# print ("AS string agsin :", num_again_string, "|type", type(num_again_string))



# Evaluate and print the result of the following expression 
#x = 10 + 3 * 2 ** 2 
# based on what you learn in the lecture explain why the output is what it is 
#  10 + 3 * 2 ** 2 
# print (x)

# write a program to swap values of two numbers enter the user 

# num1 = int (input ("enter the first number ::"))
# num2 = int (input ("enter the second number as well :"))

# num1,  num2 = num2, num1 

# print ("first number is :", num1)
# print ("second number is :", num2 )


# ask the user for a temperature in celsius (string input). convert it to float then calculate and print temperature in fahrenheit
# convert formula fahrenheitTemp = (celsiusTemp* (9/5) + 32)

# celsiustemp = input ("enter the number of the values ")
# celsiustemp = float (celsiustemp)
# FahrenheitTemp = (celsiustemp * (9/5) + 32)
# print ("Temperature in  fahrenheit", FahrenheitTemp)




#Take the radius (r) as user input and print the area.
# use the formula Area = 3.14 * r^2

# radius = input ("enter the number as well")
# radius = float (radius)
# area = 3.14 * (radius ** 2)
# print (area)
# ASk the user for principal (p), rate (R), Time (T) convert all to Float and compute simple interest 
# SI = (P*R*T)/ 100

# P = input("enter the number of principal ")
# R = input ("enter the rate number ")
# T = input("enter the number as well ")

# P = float (P)
# R = float (R)
# T = float (T)

# SI = (P * R * T)/ 100
# print (SI)


# take a decimal number as input (like 45.78) and output its 
# integer part - 45 
# fractional part - .78

# num = input ("enter the valid number ")

# num = float (num)

# interger_part = int (num)

# fractional_part = num - interger_part

# print ("integer part :", interger_part)
# print ("fractional_part :", fractional_part)


# ternary condition statement 

# age = 18 

# result = "adualt " if age >= 10 else "minor"
# print (result)




# for a given number n print it a multiple of 5 or not ?
# number = int (input ("enter the number :"))
# if number % 5 == 0:
#     print ("this number is divisible of 5")
# else:
#     print ("this number is not divisible of 5")    


# for given number n print its ODD OR EVEN 

# number = int (input ("enter the number as you want "))

# if number %2 == 0:
#     print ("the given number is even") 

# else:
#     print ("the given number is odd ")


# i = 0 

# while i < 10:
#     i+= 1
#     if (i %3 == 0):
#         continue;
#     print (i)

# for range function example 
# for i in range (1 , 100, 3):
#     print (i)

# for i in range (1, 6):
#     print (i)


# print the multiplication table for any number n [using while]
# number = int (input ("enter the number that you want "))
# i = 1
# while i <= 10:
#     print (number,"x", i ,"=", number * i)
#     i += 1 


# print odd numbers from 1 to 10 using continue [using while]

# i = 1 
# while i <= 10:
#     if (i %2 == 0):
#         i += 1
#         continue;
    
#     print (i)
#     i += 1 


# word = input ("enter the word")

# vowels = "aeiouAEIOU"

# count = 0

# for ch in word:
#     if ch in vowels:
#         count += 1

# print ("number of vowels :", count)     

# word = input("Enter a word: ")

# vowels = "aeiouAEIOU"
# count = 0

# for ch in word:
#     if ch in vowels:
#         count += 1

# print("Number of vowels:", count)

# number = int (input("enter the number as well"))
# sum = 0
# for i in range (1, number + 1 ):
#     sum += i
# print ("sum of first ",number, "natural number is", sum)



# create a function to compute a factorial of number n

# number = int (input ("enter the number as you want fot factorial :"))

# fact = 1 

# for i in range (1, number +1 ):
#     fact *= i

# print ("factorial :", fact )


# create a function to return the largest of 3 numbers a, b, and c

# def get_largest (a,b,c):
#     if (a > b and a > c):
#         return a 
#     elif b > c:
#         return b
#     else :
#         return c 
    
# print (get_largest (31,234,435))    



# number = int (input ("enter the number as you want "))

# fact = 1 

# for i in range (1, number +1 ):
#     fact *= i

# print ("your entered number factorial is :", fact)


# write a program that takes salary as input using conditional statements calculate the final tax rate based on these result 

# if salary is < 30,000 5%
# if salary is 30,000, to 70,000 15%
# if salary is above the 70,000 25%


# salary = int (input ("ente the number as you here "))
# if salary < 30000:
#     tax_rate = 0.05
# elif salary <= 70000:
#     tax_rate = 0.15
# else:
#     tax_rate = 0.25

# tax_amount = salary * tax_rate 
# final_salary = salary - tax_amount 

# print ("The tax_rate", tax_rate * 100,"%")
# print ("the tax_amount ", tax_amount)
# print ("the final salary ", final_salary)
# write a function that take two integers a and b and print all the even number between them (inclusive)

# def print_even_number(a, b):

#     for i in range (a, b+1):
#         if i % 2 == 0:
#             print (i)

# print (print_even_number(2, 100))

# write a function that print the digits of a number, n
# = 312 there a three digits in it 3, 1 and 2 we need to print them 

# [hint] the right most digit of a number N is N% 10
# and to remove the right most digit from a number we can do N = N/10


# def print_digits (n):
#     if n == 0:
#         return 0

#     count = print_digits (n // 10)
#     print (n % 10)
#     return count + 1 

# total_digits = print_digits(23804598209345301475847593852380289329832938)
# print ("total_digits", total_digits)



# write a function to return the count the number of digits is a number n

# def count_number (number):
#     if number == 0:
#         return 1
#     count = 0
#     number = abs(number)

#     while number > 0:
#         number = number // 10
#         count += 1 

#     return count 
# print (count_number(934858934578718347895734))


# name = "Muhammad Ziyad"
# age = 22

# text = {f"my name is {name} and i {age} years old"}
# print (text)


number = [1,2,5,3,2,1,5,67,7,5]
#print(len(number))

#number.append(10)
#print(number)

#number.insert(10,1000)
#print(number)

#number.sort()
#print(number)

#number.reverse()
#print (number)

#number = [10,30,50,30,40,70]

# for nums in number:
#     print (nums)

# linear search finding the valid example 

# number = [2,4,665,45,4,534,3,4,34,23,423,]

# x = 34
# indx = 0


# for num in number:
#     if num == x:
#         print (f"{x} is found at the index = {indx}")
#         break
#     indx += 1 


#tup = [5,3,2,4,9]

# sum = 0
# for val in tup:
#     sum += val

#     print ("sum", sum)
# tup = [5,3,2,4,9,9,9]
# print (tup.count(9))


# my_dict= {
#     "name": "Muhammad Ziyad",
#     "age" : 30,
#     "city" : "kpk"
# }

# print(my_dict)


# d = {
#     "name" : "Muhammad Ziyad",
#     "subjects" :["Math", "science","physics"],
#     "cgpa" : 9.5
# }

# print (d.keys())
# print (d.values ())
# print (d.items())

# print (d.get("cgpa2"))

# new_item = {"city": "swabi"}
# print (d.update(new_item))

# print (d)


# for key, values in d.items():
#     print (key, values)
    

# constructor in OOP


# class student:
#     def __init__(self,name, age, Roll_number):
#         self.name = name 
#         self.age = age 
#         self.Roll_number = Roll_number

# s1 = student("Muhammad Ziyad",22, 230238)   
# print (s1.name, s1.age, s1.Roll_number)   


# class student :
#     def __init__(self, name):
#         self.name = name 

# s = student ("Muhammad Ziyad")
# print (s.name)


# class person:
#     def __init__(self):
#         self._age = 22
#         self.name = "Muhammad Ziyad"

# p =  person ()
# print(p._age,p.name)

# class bank:
#     def __init__(self,balance):
#         self.__balance = balance 

# B = bank(5000)
# print(B._bank__balance)


# class employee:
#     start = "9am"
#     end = "5pm"

# class teacher(employee):
#     def __init__(self, subject):
#         self.subject = subject 

# t1 = teacher ("data science")

# print (t1.subject, t1.start, t1.end)


# class parent:
#     def display (self, name, age ):
#         self.name = name 
#         self.age = age 
#         print ("Name", self.name)
#         print ("Name",self.age) 

# class child(parent):
#     pass 

# c = child ()
# c.display ("Ziyad", 22)

# class employee:
#     start_time = "9am"
#     end_time = "5pm"

# class admninstaff(employee):
#     def __init__(self, role):
#         self.role = role 

# class accountant (admninstaff):
#     def __init__(self, salary, role):
#         super().__init__(role)
#         self.salary = salary 

# account1 = accountant (50000, "ca")
# print (account1.salary, account1.role, account1.start_time,account1.end_time)        


# class teacher:
#     def __init__(self, salary):
#         self.salary = salary 

# class student:
#     def __init__(self, gpa):
#         self.gpa = gpa 

# class TA(teacher, student):
#     def __init__(self, name, gpa ,salary):
#         super().__init__(salary) 
#         student.__init__(self, gpa) 
#         self.name = name  

# ta = TA("Muhammad",7.5,60000)
# print (ta.name,ta.salary,ta.gpa)



# from abc import ABC, abstractmethod 

# class Animal (ABC):
#     @abstractmethod
#     def make_sound(self):
#         pass 

# class lion (Animal):
#     def make_sound(self):
#         print ("Roar")

# class cow(Animal):
#     def make_sound(self):
#         print ("moo")


# lion = lion ()
# lion.make_sound()

# cow = cow()
# cow.make_sound()


# class dog:
#     def speak(self):
#         print ("Bark")

# class cat:
#     def speak (self):
#         print ("Meow")
    
# class rebot:
#     def speak (self):
#         print ("beep boop")


# def make_it_speak(entity):
#     entity.speak()

# d = dog()
# c = cat()
# r = rebot()

# for e in [d,c,r]:
#     make_it_speak(e)


# file = open ("data.text", "w")
# file.write("i am student of artificial intelligence \n i am form swabi and iam 22 years old \n now i am learning data science from youtube")
# file.close()


# file = open ("data.text", "r")

# line1 = file.readline()
# line2 = file.readline()

# file.close()


# file = open ("data.text", "r")
# seen = file.read()
# print (seen)
# file.close()

# with open ("data.text", "r") as f:
#     content = f.read()
#     print (content)

# with open ("data.text", "w") as f:
#     content = ("My name is Muhammad Ziyad")
#     f.write(content)
#     print (content)

import json 

# data = {
#     "name" : "Ziyad",
#     "age" : 25,
#     "salary" : 5000
# }

# json_string = json.dumps(data)
# print (json_string)


# json_data =' {"name" : "jhon", "age" : 25}'
# python_obj = json.loads(json_data)

# print (python_obj["name"])

# with open ("data.json", "r") as f:
#     data = json.load(f)
#     print (data)

import json

# python_data = {"name": "ziyad", "age" : 22}

# json_data = json.dumps (python_data)

# print (json_data)
# print (type(json_data))

# json to python converting 

# json_data = '{"name": ziyad , "age": 22}'

# python_data = json.loads(json_data)

# print (python_data)
# print (type (python_data ))


# with open ("data.json", "w") as f:
#     json.dump(data, f)


data = {"name" : "ziyad", "age" : 22}

with open ("data.json", "r") as f:
        data = json.load(f)

print (data)