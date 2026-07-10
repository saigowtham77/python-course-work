'''
class whatsappV1:
    def messages(self):
        print("You can share messages")

class whatsappV2(whatsappV1):
    def media(self):
        print("You can share images or videos")

gowtham = whatsappV1()
print("V1-Gowtham")
gowtham.messages()


srinu = whatsappV2()
print("V2-srinu")
srinu.messages()
srinu.media()


vamsi = whatsappV1()
print("V1-Vamsi")
vamsi.messages()

adarsh = whatsappV2()
print("V2-Adarsh")
adarsh.messages()
adarsh.media()

ravi = whatsappV1()
print("V1-Ravi")
ravi.messages()


class whatsappV1:
    def messages(self):
        print("You can share messages")

class whatsappV2:
    def media(self):
        print("You can share images or videos")

class whatsappV3(whatsappV1,whatsappV2):
    def links(self):
        print("You can share links")
    def documents(self):
        print("YOU can share the documents")

vamsi = whatsappV1()
print("V1-Vamsi")
vamsi.messages()

adarsh = whatsappV2()
print("V2-Adarsh")
adarsh.media()

gowtham = whatsappV3()
print("V3-Gowtham")
gowtham.messages()
gowtham.media()
gowtham.links()
gowtham.documents()


class whatsappV1:
    def messages(self):
        print("You can share messages")

class whatsappV2:
    def emojis(self):
        print("You can add emojis")

class whatsappV3(whatsappV1,whatsappV2):
    def voicenote(self):
        print("You can send voice messages")


vamsi = whatsappV1()
print("V1-Vamsi")
vamsi.messages()

adarsh = whatsappV2()
print("V2-Adarsh")
adarsh.emojis()

gowtham = whatsappV3()
print("V3-Gowtham")
gowtham.emojis()
gowtham.voicenote()


class whatsappV1:
    def messages(self):
        print("You can share messages")

class whatsappV2(whatsappV1):
    def emojis(self):
        print("You can add emojis")

class whatsappV3(whatsappV1):
    def voicenote(self):
        print("You can send voice messages")

class whatsappV4(whatsappV2,whatsappV3):
    def stickers(self):
        print("You can send the stickers")


vamsi = whatsappV1()
print("V1-Vamsi")
vamsi.messages()

adarsh = whatsappV2()
print("V2-Adarsh")
adarsh.emojis()

srinu = whatsappV4()
print("V3-Srinu")
srinu.messages()
srinu.emojis()
srinu.voicenote()

gowtham = whatsappV4()
print("V4-Gowtham")
gowtham.messages()
gowtham.emojis()
gowtham.voicenote()
gowtham.stickers()


class A:
    def a(self):
        print("Parent Class - A")
class B:
    def b(self):
        print("Parent Class - B")
class C(A,B):
    def c(self):
        print("Child Class - C")

objc = C()
objc.a()
objc.b()
objc.c()


class A:
    def a(self):
        print("Parent Class - A")
class B(A):
    def b(self):
        print("Child Class - B")
class C(B):
    def c(self):
        print("Grandchild Class - C")

objc = C()
objc.a()
objc.b()
objc.c()


class A:
    def a(self):
        print("Parent Class - A")
class B(A):
    def b(self):
        print("Child Class - B")
class C(B):
    def c(self):
        print("Child Class - C")

objc = C()
objc.a()
objc.c()

objc = B()
objc.a()
objc.b()



class A:
    def display(self):
        print("Parent Class - A")
class B(A):
    def display(self):
        super().display()
        print("Child Class - B")

b = B()
b.display()



class A:
    def display(self):
        print("Parent Class - A")
class B(A):
    def display(self):
        super().display()
        print("Child Class - B")
class C(B):
    def display(self):
        super().display()
        print("Grandchild Class - C")

c = C()
c.display()

'''
class A:
    def display(self):
        print("Parent Class - A")
class B:
    def display(self):
        print("Parent Class - B")
class C(A,B):
    def display(self):
        A.display(self)
        B.display(self)
        print("Child Class - C")

c = C()
c.display()

