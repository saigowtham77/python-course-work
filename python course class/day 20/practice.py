'''
class Redbus:
    def __init__(self,username,phoneno):
         self.username = username
         self.phoneno = phoneno
         print(f"Welcome to the redbus {self.username}")
         Redbus.banner()

    seats = {}
    for i in range(1,11):
        if i%3==0:
            seats[i]='Booked'
        else:
            seats[i]='Available'

    @classmethod
    def displayseats(cls):
        for i in cls.seats:
            print(f'|{i}|{cls.seats[i]}|')
            
    def booking(self,seatno):
        
        if Redbus.seats[seatno] == 'Booked':
            print("Already Booked")
            
        else:
            Redbus.seats[seatno] = f'Booked by {self.username}'
            print(f"Hello {self.username}, You have Sucessfully Booked the seat")

    @staticmethod
    def banner():
        print("20% discount is going on fofr AP/TS Router")

gowtham = Redbus('Gowtham',9876543210)
gowtham.displayseats()
gowtham.booking(1)
gowtham.displayseats()

srinu = Redbus('Srinu',9876543210)
srinu.displayseats()
srinu.booking(10)
srinu.displayseats()

vamsi = Redbus('Vamsi',9876543210)
vamsi.displayseats()
vamsi.booking(6)
vamsi.displayseats()

adarsh = Redbus('Adarsh',9876543210)
adarsh.displayseats()
adarsh.booking(8)
adarsh.displayseats()


class Linkdin:
    def __init__(self,name,email,password):
        self.name = name
        self.email = email
        self.password = password
        print(f"Welcome to the Linkdin {self.name}")
        
gowtham=Linkdin('gowtham','gowtham@gmail.com','gowtham@123')
srinu=Linkdin('srinu','srinu@gmail.com','srinu@123')
vamsi=Linkdin('vamsi','vamsi@gmail.com','vamsi@123')
adarsh=Linkdin('adarsh','adarsh@gmail.com','adarsh@123')
ravi=Linkdin('ravi','ravi@gmail.com','ravi@123')

'''
class Linkedin:
    def __init__(self,name,email,password):
        self.name = name
        self._email = email
        self.__password = password

    @property
    def accessemail(self):
        return self._email

    @accessemail.setter
    def accessemail(self,newemail):
        self._email=newemail

    def getpassword(self):
        return self.__password

    def setpassword(self,newpassword):
        self.__password=newpassword
    
gowtham=Linkedin('gowtham','gowtham@gmail.com','gowtham@123')
print(gowtham.name)
gowtham.name='gowthamkumar'
print(gowtham.name)

print(gowtham.accessemail)
gowtham.accessemail='gowthamkumar@gmail.com'
print(gowtham.accessemail)

print(gowtham.getpassword())
gowtham.setpassword('gowthamkumar@123')
print(gowtham.getpassword())
