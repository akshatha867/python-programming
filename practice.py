# student_name=input("Enter student name:")
# marks1=int(input("Enter marks for subject1:"))
# marks2=int(input("Enter marks for subject2:"))
# marks3=int(input("Enter marks for subject3:"))
# total_marks=marks1+marks2+marks3
# average=total_marks/3

# print("Name",student_name)
# print("Total marks:",total_marks)
# print("Average marks:",average)

# a=int(input())
# print(a)

# marks=30
# if marks>=40:
#     print("pass")

# marks=7
# if marks%2 == 0:
#     print("Even")
# else:
#     print("Odd")

# marks=65
# if marks>=100:
#     print("not valid ")
# elif marks>=90 :
#     print("A")
# elif marks>=75:
#     print("B")
# elif marks>=60 :
#     print("c")
# elif marks>=40:
#     print("D")
# else:
#     print("Fail")
    
# age=22
# has_license=True

# if age>=18:
#     if has_license:
#         print("Can drive")
#     else:
#         print("License required")
# else:
#     print("Not eligible")

# marks=55
# attendance=75

# if marks>=55 and attendance>=75:
#     print("pass")



# for i in range(1,11):
#     print(i)

# n=int(input("Enter a number:"))
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print(sum)

# n=int(input("Enter a number:"))
# evenCount=0
# oddCount=0
# for i in range(1,n+1):
#     if i%2==0:
#         evenCount+=1
#     else: 
#         oddCount+=1
# print("Even count is",evenCount)
# print("Odd count is",oddCount)

# n=int(input("Enter a number to reverse:"))
# rev=0
# while(n>0):
#     rem=n%10
#     rev=rev*10+rem
#     n=n//10
# print(rev)

# n=int(input("Enter a number:"))
# count=0
# if n==0:
#     print("Count is 1")
# else:
#    while(n>0):
#       n//=10
#       count+=1
#    print(count)

# n=int(input("Enter a number:"))
# is_Prime=0

# for i in range(2,n+1):
#     if n%i==0:
#         is_Prime+=1
# if is_Prime>1:
#     print("Not a prime number")
# else:
#     print("Prime number")
    
# n=int(input("Enter a number:"))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# print(count)

# n=int(input("Enter a number:"))
# n=abs(n)
# is_Prime=True

# if (n<2):
#     print("Neither prime nor composite")
# else:
#     for i in range(2,int(n**0.5)+1):
#         if n%i==0:
#             is_Prime=False
            
#             break
    
#     if(is_Prime):
#         print("Prime")
#     else:
#         print("Not prime")


n1=int(input("Enter a number 1:"))
n2=int(input("Enter a number 2:"))

for i in range(1,min(n1,n2)+1):
    if n1%i ==0 and n2%i==0:
       gcd=i

print(gcd)

            