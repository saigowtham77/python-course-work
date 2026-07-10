'''
n=int(input("Enter the size: "))

for row in range(n):
    for col in range(n):
        print('*',end=' ')
    print()
    

n=int(input("Enter the size: "))

for row in range(n):
    for col in range(n):
        print(col%2,end=' ')
    print()
    

n=int(input("Enter the size: "))

for row in range(n):
    for col in range(n):
        print((col+row)%2,end=' ')
    print()

n=int(input("Enter the size: "))

for row in range(n):
    for col in range(n):
        print(int(col+row<=n-1),end=' ')
    print()
  
n=int(input("Enter the size: "))

for row in range(n):
    for col in range(n):
        print(int(col+row>=n-1),end=' ')
    print()

n=int(input("Enter the size: "))
c=1
for row in range(n):
    for col in range(n):
        print(str(c).zfill(2),end=' ')
        c+=1
    print()

n=int(input("Enter the size: "))
for row in range(n):
    for col in range(row+1):
        print('*',end=' ')
    print()

n=int(input("Enter the size: "))
for row in range(n):
    for col in range(n-row):
        print('*',end=' ')
    print()

c=65
n=int(input("Enter the size: "))
for row in range(n):
    for col in range(n-row):
        print(chr(c),end=' ')
        c+=1
    print()

n=int(input("Enter the size: "))

for row in range(n):
    for spc in range(row):
        print(' ',end=' ')    
    for col in range (n-row):
        print('*',end=' ')
    print()
'''
n=int(input("Enter the size: "))
m=n//2
for row in range(n):
    if row<=m:
        for col in range(row+1):
            print('*',end=' ')
    else:
        for col in range(n-row):
            print('*',end=' ')
    print()
