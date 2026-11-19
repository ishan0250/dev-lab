num1=int(input)
num2=int(input)
if num1>num2:
    print("Num1 is graeter")
else:
    print("num is greater")
char=input("Enter the gender")
if char=="M":
    print('god morning sir')
else:
    print("good morning mam")
    
num=int(input("enetr the number"))
if num%2==0:
    print("Even numver")
else:
    print('odd')
    
age=int(input("Enter the age "))
name=input("Enter the name")
if age>18:
    print(f"Hello {name},you are eligible for voting")

year=int(input("Enter the year"))
if year%400==0 or year%4==0 and year%100!=0:
    print("leap year")
else:
    print("not a leap year")

temp=float(input("Enter the temperature"))
if temp<0:
    print("Freezing Cold")
elif temp<10:
    print("Very Cold")
elif temp<20:
    print("Cold")
elif temp<30:
    print("Pleasant")
elif temp<=40:
    print("Hot")
else:
    print("Very Hot")
    
n=int(input("Enter"))
for i in range(n):
    print("Hello,World!")
for i in range(1,n+1):
    print(i)
for i in range(n,0,-1):
    print(i)
for i in range(1,11):
    print(f"{n}*{i}={n*i}")
sum=0
for i in range(1,n+1):
    sum+=i
print(sum)
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)
sum_even=0
sum_odd=0
for i in range(1,n+1):
    if i%2==0:
        sum_even+=i
    else:
        sum_odd+=i
print(sum_even)
print(sum_odd)
n=int(input())
for i in range(1,n+1):
    if n%i==0:
        print(i)
for i in range(1,int(n**0.5)+1):
    if n%i==0:
        print(i)
        if i!=n//i:
            print(n//i)
          