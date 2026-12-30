#1) write a program to find greatest among two numbers

a = int(input("enter the number"))
b = int(input("enter the number"))
if a > b:
    print(a, "is greater")
else:
    print(b, "is greater")

#2) write a program to find greatest among three numbers

a = int(input("enter the number"))
b = int(input("enter the number"))
c = int(input("enter the number"))
if a >b and b> c:
     print(a, "is greater") 
elif b > a and b > c:
     print(b, "is greater")
else:
     print(c, "is greater")       

#3) write a program to check whether the number is positive or negative    
num = int(input("enter an integer:"))
if num >= 0:
    print(num,  " is an positive integer ")
else:
    print(num, "is a negative number")   

 #4) write a program to check whether the number is even or odd   

number = int(input("enter an integer:")) 
if number % 2 == 0:
    print(number, "is an even number")
else:
    print(number, "is an odd number")

#5 write a program to check voting eligibility of a person

age = int(input("enter your age "))
if age >= 18:
    print("you areeligible for voting")     
else:
    print("you are not eligible to vote")

#6write a program to check whether the year is leap year or not    


year = int(input("enter any year"))
if (year % 4 == 0) and (year % 400 == 0 or year % 100 != 0 ):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")

#7 write a program to check given digit present in number or not    

n = 123456785
digit = input("enter the digit to be searched")
if digit in str(n):
    print(digit, "is present in", n)
else:
    print(digit, "is not present in", n)  

    # write a program to check given character is upper case , lower case , digit, other ?

    ch = input("enter any thing")
    if ch > A and ch < Z:
        print(ch, "is an upper case character")
    elif ch > a and ch < z:
        print(ch, "is a lower case character")
    elif ch > 0 and ch < 9:
        print(ch, "is a digit")
    else:
        print(ch, "is a special character")   
        