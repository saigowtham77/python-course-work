'''
for var in seq:
   stmnts
seq:str,list,tuple,set,dict,range()

s = 'python programing'
for ch in s:
    print(ch)

products = ['laptop','mouse','keyboard','charger']
for product in products:
    print(product)

names = ('srinivas','gowtham','vamsi','ravi')
for names in names:
    print(names)

s = ('python','mysql','c','java')
for s in s:
    print(s)

s = 'python programming'
for ind in range (len(s)):
    print(ind,s[ind])

products = ['laptop','mouse','keyboard','charger']
for i in range(len(products)):
    print(i,products[i])

s = 'python programing'
for i in enumerate(s):
    print(i[0],i[1])

products = ['laptop','mouse','keyboard','charger']
for i in enumerate(products):
    print(i[0],i[1])

d = {'pen':10,'book':50,'bag':2000,'pencil':5}
for i in enumerate(d):
    print(i[0],i[1],d[i[1]])

for i in range(20):
    if i == 15:
        break
    print (i)

for i in range(20):
    if i == 15:
        continue
    print (i)

if for def class  

for i in range(1,11):
    pass
    
'''

pin = 1234
for i in range(5):
    epin = int(input("Enter the pin: "))
    if pin == epin:
        print("Unlock the phone")
        break
    else:
        print("Incorrect pin, try again")

else:
    print("Try again after 60 sec")

        




