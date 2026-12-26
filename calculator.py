def get_number():
        num1=int(input("enter first number:"))
        num2=int(input("enter second number:"))
        return num1,num2
def get_add(a,b):
        return a+b
def get_subtract(a,b):
        return a-b
def get_multiply(a,b):
        return a*b
def get_divide(a,b):
        return a/b
def get_remainder(a,b):
        return a%b

while True:
 print("1. Addition (+)")
 print("2. Subtraction (-)")
 print("3. Multiplication (*)")
 print("4. Division (/)")
 print("5. Remainder (%)")


 choice = int(input("Choose an operation: "))
 if choice==1:
     a, b=get_number()
     result=get_add(a,b)
     print("result:",result)
 elif choice==2:
        a,b=get_number()
        result=get_subtract(a,b)
        print("result:",result)
 elif choice==3:
         a,b=get_number()
         result=get_multiply(a,b)
         print("result:",result)
 elif choice==4:
        a,b=get_number()
        while b==0:
                print("cannot divide by zero")
                b=int(input("enter second number again:"))
        result=get_divide(a,b)
        print("result:",result)
 elif choice==5:
            a,b=get_number()
            while b==0:
                            print("cannot remainder by zero")
                            b=int(input("enter second number again:"))
            result=get_remainder(a,b)
            print("result:",result)
 elif choice==0:
         break
 
 else:
        print("invalid choice!")
 answer=input("do you want to continue? [yes/no]").lower()
 if answer=="no":
         break
print()    

