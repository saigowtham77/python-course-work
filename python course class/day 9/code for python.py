'''sales = int(input('Enter the sales:'))
if sales>1000:
    print("Display the Best seller tag")
    
eligible = input("Eligible Account:")
verified=input(" Meta Verified Subcription:")
if eligible=='true' and verified=='true':
   print("Verified Badge Granted")
   
credentails = ('admin','admin@123')
uname = input("Username:")
pwd = input("Password:")

if (uname,pwd) == credentails:
    print("Login Sucessfull")
else:
    print("Login Failed")
    
p=('laptop','mobiles','watch')
print('Available Products: Laptop,Mobiles,Watch')
product=input("Seach Product:")
if product in p:
      print("Product Found")
else:
      print("Not Found")

bill = int(input("enter the bill:"))
if bill>99:
           print("Final Bill Amount:",bill)
else:
           print("Final Bill Includes Delivery Charges:",bill+40)
'''

fa = input("Follows Account: ")
cf = input("Close Friend: ")

if fa == 'True':
    if cf == 'True':
        print("Story Vissible")
    else:
        print("Not in Close Friends LIst")
else:
    print("Follows the Account First")











