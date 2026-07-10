'''
prices = list(map(int,input("Enter the Prices").split()))

bill=0
for i in prices:
    bill += 1

print("Bill:",bill)

pwd = input("Enter the strings:")
uc=lc=dc=sc=0
for i in pwd:
    if i.isalpha():
        if i.isupper():
            uc+=1
        else:
            lc+=1
    elif i. isdigit():
        dc+=1
    else:
        sc+=1
print("Uppercase:",uc)
print("Lowercase:",lc)
print("Digit:",dc)
print("Specialcharcters:",sc)


prices = list(map(int,input("Enter the Prices:").split()))

bill=0
for i in prices:
    bill += 1

print("Bill:",bill)


movies = input("Enter the movies:").split()

for i in range(len(movies)):
    print(i+1,'.',movies[i])

records = eval(input())
print("Highest Salary:",max(records.values()))
print("Lowest Salary:",min(records.values()))
print("Average Salary:",sum(records.values())/len(records))

scores = list(map(int,input("Enter the score: ").split()))
tr=bd=db=0
for i in scores:
    if i == 4 or i==6:
        bd+=1
    elif i==0:
        db+=1
    tr+=i
print("Total Runs:",tr)
print("Boundaries:",bd)
print("Dot Balls:",db)

attempts=0
pin=1234

while attempts<3:
    epin = int(input("Enter thepin:"))
    if epin==pin:
        print("Acess Granted")
        break
    attempts+=1
else:
    print("Card Blocked")

c=0
while True:
    items = input("Enter the items or exit: ")
    if items == "exit":
        print("Total no of items:",c)
        break
    c+=1

at =3
correct = 'python'
while at > 0:
    ans = input("Enter the answer:")
    if ans == correct:
        print("You Win")
        print("Lives Remaning:",at)
        break
    at-=1
else:
    print("Game Over\nLives Remaining: 0")

s='looping'
i=0
j=len(s)-1
while i<=j:
    print(s[i],s[j])
    i+=1
    j-=1

3-2000
3-500
3-100
1-50
'''
amount = int(input("Enter the amount"))
notes = [2000,500,100,50,10]
for i in notes:
    req = amount//i
    amount = amount%i
    if req!=0:
        print(req,i)
    
