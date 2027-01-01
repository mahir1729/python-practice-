
# write a program to print a number from 1 to 100

#for i in range (1,101):
    #print(i, end = " ")


    # print all even numbers from 1 to 100

#for i in range(1,101):
        #if i % 2 == 0 :
            #print(i, end = " ")

# write a program to find the sum of natural number 

#n = int(input("enter the number"))
#sum = 0
#for i in range(1,n+1):
        #sum = sum + i
#print("sum of natural numbers:", sum)


# write an program to find the sum of all even numbers from given numbers 

#n = int(input("enter the number"))
#sum = 0
#ec = 0
#for i in range (n+1):
    #if i % 2 == 0:
        #sum = sum + i
        #ec = ec + 1
#print("sum of even numbers:", sum)
#print("count of even numbers:", ec)

# write a program to find all the numbers divisible by 3 and 5 from 1 to 100

#for i in range (1,201):
        #if i % 3 == 0 and i % 5 == 0:
               # print(i, end = " ")

# write program to find all number divisible by 5 or 7 from 1 to 100

#for i in range (1,101):
    #if i % 5 == 0 or i % 7 == 0:
        #print(i, end = " ")

# write a program to print multiplication table of given number
#n = int(input("enter the number"))
#for i in range(1,11):
    #print(n,"X", i ,"=", n*i)

# write a program to find the factorial of given number
n = int(input("enter the number"))
fact = 1
for i in range(1,n+1):
    fact = fact * i
print("factorial of", n, "is", fact)