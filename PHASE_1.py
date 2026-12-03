# print(bin(13)) #to convert 13 to binary
# print(ord("A")) #
# print(chr(65))

# import dis

# def f(x):
#     return x * 2 + 1

# dis.dis(f)
# grid = [[0] *3 ]*3
# grid[0][0]= 9
# print(grid)

# *first, rest = [1,2,3]
# print(first)

# a = [1,2]
# b = a
# b.append(3)
# print(id(a), id(b))

# x = 8
# y = x
# print(id(x))
# y +=1
# print(id(y))


# bug = [[0]*3]*3
# bug[0][0] = 5
# print(bug)

# fxbug = [[0 for _ in range(3)] for _ in range(3)]
# fxbug[0][0] = 5
# print(fxbug)

# new_c = []
# cc = []
# for items in range(3):
#     new_c.append(0)
#   # cc.cop(new_c)
# for items in range(3):
#     cc.copy(new_c)
# print(cc)

# cc[0][0] = 5
# print(cc)
# from copy import deepcopy

# original = [[1,2], [3,4]]
# duolicate = original.copy()
# print(duolicate)
# od = deepcopy(original)
# original[0].append(999)
# print(od)
# print(duolicate)

# print(type(5), type(5.0), type('5'), type(True), type(None))




# Ex 4.1  Warm-up  Print the type of 7, 7.0, "7", True, and None.
# Ex 4.2  Warm-up  Show that bool is a subclass of int using isinstance and arithmetic.

# print(type(7), type(7.0), type("7"), type(True), type(None))

# print(isinstance(True, int), True + True == 2)


# Ex 4.3  Warm-up  Convert "42" to an int and 42 to a string. Then try int("12.5") and read the error.
# Ex 4.4  Core  Show 0.1 + 0.2 three ways: raw float, math.isclose, and Decimal from strings. Explain each result.
# Ex 4.5  Core  Print round(0.5), round(1.5), round(2.5), round(3.5). State the rule you see. Then use Decimal("2.5").quantize(Decimal("1"), rounding="ROUND_HALF_UP").

# print(int("42"), str(42))
# int("12.5")

# print(0.1 + 0.2)
# from math import isclose
# print(isclose(0.1 + 0.2, 0.3))
# from decimal import Decimal
# print(Decimal("0.1") + Decimal("0.2"))

# print(round(0.5)) #ROUND_EVEN
# print(round(1.5)) #ROUND_EVEN
# print(round(2.5)) #ROUND_EVEN
# print(round(3.5)) #ROUND_EVEN

# print(Decimal("2.5").quantize(Decimal("1"), rounding="ROUND_HALF_UP"))


# For the characters A, é, €, 😀, print the character count and UTF-8 byte count.
# print(len('A'))
# print(len('é'))
# print(len('€'))
# print(len('😀'))
# print("--------------")


# print(len('A'.encode("utf-8")))
# print(len('é'.encode("utf-8")))
# print(len('€'.encode("utf-8")))
# print(len('😀'.encode("utf-8")))

# Using only string methods, turn "  Ada Lovelace  " into "ada-lovelace".

# chr = "  Ada Lovelace  "
# x= chr.strip().replace(" ", "-")
# print(x)

# #Stretch  [Stripe]  Split 100.00 dollars among 3 people using integer cents so that the total always adds back to exactly 10000 cents. No cent may be lost or created.

# from decimal import Decimal, ROUND_HALF_UP

# amount_shared = 100
# Sharers = 3 

# amount_cents = 100 * 100

# remainder = amount_cents % Sharers
# amount_per_person = []

# for times in range(Sharers):
#         normalshare = amount_cents // Sharers
#         if times < remainder:
#             normalshare += 1
#         else:
#             normalshare 
#         amount_per_person.append(normalshare)
# print(amount_per_person)


 

# print("é" == "é") 
# print(ord("é"))
# import unicodedata

# unicodedata.normalize("NFC", "é")
# print("é" == "é") 
# print("é" == unicodedata.normalize("NFC", "é"))

# # Ex 5.1  Warm-up  Evaluate by hand, then check: 17 / 5, 17 // 5, 17 % 5, 2 ** 3 ** 2, -2 ** 2.
# print(17/5) #3.33
# print(17 // 5) #3
# print(17 % 5) #2
# print( 2 ** 3 ** 2) #512
# print(-2**2) #-4


# # Ex 5.2  Warm-up  Write expressions for: is n even; is n between 10 and 20 inclusive; is s empty.

# # n%2 == 0
# # 10 <= n <= 20 
# # len(s) == 0

# # Ex 5.3  Warm-up  Predict: 0 or "x", "" and 5, 3 and 4, not 0, [] or [1].
# # print(0 or "x") #"x"
# # print("" and 5) #""
# # print(3 and 4) #4
# # print(not 0) #true
# # print([] or [1]) #[1]

# # Ex 5.4  Core  Convert 98765 seconds into days, hours, minutes and seconds using divmod.

# # minutes, seconds = divmod(98765, 60)
# # print(f"{minutes} minutes, {seconds} seconds")
# # # print(f"{hours} hours, {seconds} seconds")
# # hours,minutes = divmod(minutes, 60)
# # print(f"hours:{hours}, minutes:{minutes}, seconds:{seconds}")
# # days, hours = divmod(hours, 24)
# # print(f"days: {days}, hours:{hours}, minutes:{minutes}, seconds:{seconds}")

# # Ex 5.5  Core  Write a one-line boolean expression for leap years (divisible by 4, except centuries unless divisible by 400). Test 1900, 2000, 2024, 2100.

# # def check_leap_year(a):
# #     if a % 4 == 0 and (a % 400 ==0 or a%100 != 0):
# #           print("it's a leap year")
# #     else:
# #          print("not a leap year")
          

# # check_leap_year(1900)
# # check_leap_year(2000)
# # check_leap_year(2024)
# # check_leap_year(2100)

# print(int("٣")) 
# print(-7//2)
# print(-7 % 2)
# print(7 % -2)

# Ex 5.6  Core  Using the clock idea, compute the hour after adding n hours to 9 on a 12-hour clock, including n = 100.

# def clock12format(hours,currenttime):
#     result = (hours + currenttime) % 12
#     if result == 0:
#         return f"in {hours}hours the time will be 12am/pm on a 12 hours clock" 
#     else:
#         return f"in {hours}hours the time will be {result}am/pm on a 12 hours clock" 


# print(clock12format(99, 9))

# print("Hello")
# print("a", "b", sep="-", end="!\n")
# import sys
# print("something went wrong", file=sys.stderr)
# name, price = "Ada", 1234.5
# print(f"Hello, {name}!")
# print(f"{price:,.2f}") #1,234.50
# print(f"{name:>10}|") #right-align in width 10
# x=5
# print(f"{x=}")
# print(f"|{name:<10}") #left align in width 10
# print(f"{name!r}") #'Ada' (shows quotes: the repr)


#input() shows the prompt, waits for the user to press Enter, and returns a string, always,
#even if they typed digits. To use it as a number you must convert it, and conversion can fail. 
#The big principle: outside data is untrusted. Users mistype, files get corrupted, networks return junk,
#and attackers send deliberately bad data. Before using any outside value, check four things: its type (is it a number?),
#its range (is it sensible?), its length (could it be huge?) and its format (does it look right?). Here is the standard safe-input pattern, with a walkthrough:

# def read_int():
#     while True:
#         text = input().strip()
#         try:
#             int(text)
#             return text
#         except ValueError:
#             print(f"{text!r} is not a number")

# print(read_int())

# Ex 6.2  Warm-up  Format 1234567.891 as 1,234,567.89, 0.256 as 25.6%, and 42 as 00042.
# a = 1234567.891
# b = 0.256
# c = 42
# print(f" a= {a:,.2f}, b ={b:.1%}, c={c:05d}")

# Ex 6.3  Warm-up  Ask for a name with input() and greet the user. What happens if the user just presses Enter?
 
# user = input("input user's name: ")
# print(f"hello {user}")


#Ex 6.4  Core  Write read_float(prompt) that keeps asking until the user enters a valid finite number. 
# Make sure nan, inf, and empty input are rejected.
# import math
# def read_float(prompt):
#     while True:
#         text = input(prompt)
#         try:
#             container = float(text) 
#             if math.isfinite(container) == True:
#                 return container
#         except ValueError:
#                 print(f"{text!r} is not a finite number")


# print(read_float("write a finite number"))

# import sys
# def read_int(prompt):
#     while True:
#         try:
#             text = input(prompt)
#             int(text)
#             return text
#         except ValueError:
#             print(f"{text!r} is not a finite number")
#         except (KeyboardInterrupt, EOFError):
#             print(f"Exiting Gracefully Good bye!")
#             sys.exit(0)

# read_int("input a finite number: ")


# Ex 7.1  Warm-up  Write code that triggers each of these on purpose:
# NameError, TypeError, ValueError, ZeroDivisionError, IndexError, KeyError.

# print(total)
# print(2 + "2")
# print(int("asd"))
#2/0
# name=[1,2]
# name[2]

# Ex 7.4  Core  Write safe_divide(a, b) that returns None with a printed message on division by zero, 
# using try/except ZeroDivisionError and no bare except.


# def parse_age(text):
#     try:
#         age = int(text)
#         if not 0 <= age <= 150:
#             print("Error: Age must be between 0 and 150.")
#     except ValueError:
#         print("Error: Invalid input. Please enter a valid integer.")

# parse_age("25")  # Valid input
# parse_age("-5")  # Invalid input (out of range)

# Ex 7.7  Core  Show that a bare except: makes Ctrl+C unable to stop a loop, then fix it.

# def Infinity():
#     while True:
#         try:
#             x = 1
#             x += 1
#         except KeyboardInterrupt:
#             print(f"you pressed Ctrl+C, exiting gracefully")

# Infinity()

# Ex 7.8  Stretch  [Amazon]  Explain what "fail fast" means. 
# Show a function that validates inputs at the top and compare it with one that fails deep inside.

# x = list(filter(None, [0, 1, False, True, "", "python"]))
# print(x)

def process_ordered(**orders):
    
