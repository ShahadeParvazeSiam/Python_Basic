# calculator Project
# it will do sum,sub,multiply,divide,avg of two numbers 
def sum(num1,num2):
    return num1 + num2 

def sub(num1,num2):
    return num1 - num2 

def multiply(num1,num2):
    return num1 * num2 

def divide(num1,num2):
    return num1 / num2 

def avg(num1,num2):
    return (num1 + num2) / 2 

print ("Enter your operator number: \n " "1. Addition\n" "2. Subtraction\n" "3. Multiply\n" "4. Divide\n" "5. Average\n")

select = int(input("Enter your operator number from 1 to 5: "))

number1 = int(input("Enter your first number: "))
number2 = int(input("Enter your second number: "))

if select == 1 :
    print ("Sum of two numbers is : ", sum(number1,number2) )
elif select == 2 :
    print ("Subtraction of two numbers is : ", sub(number1,number2) )
elif select == 3 :
    print ("Multiply of two numbers is : ", multiply(number1,number2) )
elif select == 4 :
    print ("Divition of two numbers is : ", divide(number1,number2) )
elif select == 5 :
    print ("Average of two numbers is : ", avg(number1,number2) )
else :
    print ("Sorry! You enter other operator!")