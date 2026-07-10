'''
class Instagram:
    def login(self,username,password):
        self.username = username
        print(f"{self.username},Welcome to the Instagram")

gowtham = Instagram()
gowtham.login('Gowtham',1234)

srinu = Instagram()
srinu.login('Srinu',1234)

vamsi = Instagram()
vamsi.login('Vamsi',1234)

adarsh = Instagram()
adarsh.login('Adarsh',1234)

'''
class Redbus:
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
            Redbus.seats[seatno] = 'Booked'
            print("Sucessfully Booked")

gowtham = Redbus()
gowtham.displaysaetno()
gowtham.booking(1)
gowtham.booking(7)
gowtham.booking(9)
gowtham.displayseats()

        
