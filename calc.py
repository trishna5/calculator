print("Please select operation -\n"
      "1. Add\n"
      "2. Subtract\n"
      "3. Multiply\n"
      "4. Divide\n")
ch=int(input("Enter your choice btw 1-4:"))
def sum(n1,n2):
    return n1+n2 
def sub(n1,n2):
    return n1-n2 
def mul(n1,n2):
    return n1*n2 
def div(n1,n2):
    return n1/n2 
n1=int(input("enter no1:"))
n2=int(input("enter no2:"))
if(ch==1):
    print(f"{n1}+{n2}=",sum(n1,n2))
elif(ch==2):
    print(f"{n1}-{n2}=",sub(n1,n2))
elif(ch==3):
    print(f"{n1}*{n2}=",mul(n1,n2))
elif(ch==4):
    print(f"{n1}/{n2}=",div(n1,n2))
else:
    print("Invalid input")