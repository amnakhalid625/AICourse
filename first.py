a=10
b=90
mux=max(a,b)
print(mux)

# or

a=12
b=67
if(a>b):
  print("a is greater than b")
  print(a)

else:
  print("b is grater than a")
  print(b)

# find the maximum number between three numbers

vars=[1,45,67]
print(max(vars))


num=7
if(num>0):
    print(" number is positive")
elif(num<0):
  print("number is negative")  

else:
  (print("number lis zero"))


  # 4. Write a Python program to check whether a number is divisible by 5 and 11 or
# not

num=55
if(num%5==0 and num%11==0):
    print("number is divisible by 5 and 11")
elif(num%11==0):
    print("number is divisible by 11")
elif(num%5==0):
    print("number is divisible by 5")
    
else:
    print("number is not divisible by 5 or 11")

# 5. Write a Python program to check whether a number is even or odd.

checkNum=5
if(checkNum%2==0):
    print("number is even")
else:
    print("number is odd")


# leap year or not

year=2008
if(year%4==0 and year%100!=0):
    print("this year is leap ")
else:
    print("this year is not leap")



# 7. Write a Python program to input any alphabet and check whether it is vowel
# or consonant

checkNum='r'
if(checkNum=='a' or checkNum=='e' or checkNum =='i' or checkNum == 'o' or checkNum == 'u'):
        print("charcter is vowel")
        
else:
        print("charcter is constant")


        

# Check whether a character is uppercase or lowercase alphabet

char = input("Enter a character: ")

if char.isupper():
    print("Character is uppercase.")
elif char.islower():
    print("Character is lowercase.")
else:
    print("Not an alphabet letter.")
# 9. Input week number and print weekday

week_num = int(input("Enter week number (1-7): "))

if week_num == 1:
    print("Monday")
elif week_num == 2:
    print("Tuesday")
elif week_num == 3:
    print("Wednesday")
elif week_num == 4:
    print("Thursday")
elif week_num == 5:
    print("Friday")
elif week_num == 6:
    print("Saturday")
elif week_num == 7:
    print("Sunday")
else:
    print("Invalid week number.")


# Input month number and print days in that month
month = int(input("Enter month number (1-12): "))

if month == 2:
    print("28 or 29 days")
elif month in [1, 3, 5, 7, 8, 10, 12]:
    print("31 days")
elif month in [4, 6, 9, 11]:
    print("30 days")
else:
    print("Invalid month number.")



# Count minimum number of notes in a given amount

amount = int(input("Enter amount: "))
notes = [2000, 500, 200, 100, 50, 20, 10, 5, 2, 1]

for note in notes:
    if amount >= note:
        count = amount // note
        amount %= note
        print(f"{note} : {count}")



# Input marks and calculate percentage and grade

p = float(input("Physics: "))
c = float(input("Chemistry: "))
b = float(input("Biology: "))
m = float(input("Math: "))
comp = float(input("Computer: "))

total = p + c + b + m + comp
percentage = total / 5

print("Percentage:", percentage)

if percentage >= 90:
    print("Grade: A")
elif percentage >= 80:
    print("Grade: B")
elif percentage >= 70:
    print("Grade: C")
elif percentage >= 60:
    print("Grade: D")
elif percentage >= 40:
    print("Grade: E")
else:
    print("Grade: F")



#  Input basic salary and calculate gross salary


basic = float(input("Enter basic salary: "))

if basic <= 10000:
    hra = basic * 0.20
    da = basic * 0.80
elif basic <= 20000:
    hra = basic * 0.25
    da = basic * 0.90
else:
    hra = basic * 0.30
    da = basic * 0.95

gross_salary = basic + hra + da
print("Gross Salary:", gross_salary)



# Electricity bill calculator

units = float(input("Enter electricity units: "))

if units <= 50:
    bill = units * 0.50
elif units <= 150:
    bill = 50 * 0.50 + (units - 50) * 0.75
elif units <= 250:
    bill = 50 * 0.50 + 100 * 0.75 + (units - 150) * 1.20
else:
    bill = 50 * 0.50 + 100 * 0.75 + 100 * 1.20 + (units - 250) * 1.50

surcharge = bill * 0.20
total = bill + surcharge

print("Total Electricity Bill:", total)


# Print multiplication table
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# Calculate factorial using if-else

num = int(input("Enter a number: "))
factorial = 1

if num < 0:
    print("Factorial does not exist for negative numbers.")
elif num == 0:
    print("Factorial is 1.")
else:
    for i in range(1, num + 1):
        factorial *= i
    print("Factorial is:", factorial)

