for i in range(1,4):
    for j in range(1,4):
        print("*",end=" ")
    print()
print()
for i in range(1,5):
    for j in range(i):
        print("*",end=" ")
    print()

for i in range(4,0,-1):
    for j in range(i):
        print("*",end = " ")
    print()
print()

for i in range(1,5):
    for j in range(4-i):
        print(" ",end="")
    for j in range(i):
        print("*",end=" ")
    print()

for i in range(1,5):
    for j in range(1,i+1):
        print(j,end=" ")
    print()