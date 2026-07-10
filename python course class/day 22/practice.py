'''
"INHERITANCE METHOD"
class HotStar:
    def __init__(self,name,phono):
        self.name = name
        self.phono = phono
        print(f"Welcome the Jio HotStar, {self.name}")
    def dashboard(self):
        print("-----------Dashboard Displayed---------")
    def search(self):
        print("You can search for content")
    def history(self):
        print("You can checkout your history")
    def quality(self):
        print("Video Quality: 720")
    def audio(self):
        print("stereo - Audio setting")
    def ads(self):
        print("Ads will run")
    def access(self):
        print("You can login to the single access")
    def login(self):
        print("You can login to the single device")

class PremiumHotStar(HotStar):
    def __init__(self,name,phono):
        self.name = name
        self.phono = phono
        print(f"Welcome the Jio Premium HotStar, {self.name}")
    def quality(self):
        print("Video Quality: 1080")
    def audio(self):
        print("Dolby - Audio setting")
    def ads(self):
        print("Ads won't run")
    def access(self):
        print("You have unlimited content")
    def login(self):
        print("You can login upto 2-3 device")


srinu = HotStar('Srinu',9876543210)
srinu.dashboard()
srinu.search()
srinu.history()
srinu.quality()
srinu.audio()
srinu.ads()
srinu.access()
srinu.login()

gowtham = PremiumHotStar('Gowtham',9876123450)
gowtham.dashboard()
gowtham.search()
gowtham.history()
gowtham.quality()
gowtham.audio()
gowtham.ads()
gowtham.access()
gowtham.login()


"METHOD OVER LOADING"
class Number:
    def __init__(self,n):
        self.n=n
    def __add__(self,other):
        return self.n+other.n
    def __sub__(self,other):
        return self.n-other.n
    def __mul__(self,other):
        return self.n*other.n
    def __truediv__(self,other):
        return self.n/other.n
    def __gt__(self,other):
        return self.n>other.n
    def __lt__(self,other):
        return self.n<other.n
    def __eq__(self,other):
        return self.n==other.n
    def __str__(self):
        return str(self.n)

a = Number(20)
b = Number(10)

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a>b)
print(a<b)
print(a==b)
print(a,b)

'''

class BankAccount:
    
