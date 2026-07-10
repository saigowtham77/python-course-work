'''
def primenumber(num):
    res=[]
    for n in range(2,num+1):
        for i in range(2,n//2+1):
            if n%i==0:
                break
        else:
            res.append(n)
    return res

def genarators(res):
    for i in res:
        yield i

res = primenumber(50)
gen = genarators(res)

for i in range(len(res)):
    print(next(gen))

def display(name,id,batch,course):
    print("name:",name)
    print("id:",id)
    print("batch:",batch)
    print("course:",course)

name = input("Enter the name : ")
id = input("Enter the id : ")
batch = input("Enter the batch : ")
course = input("Enter the course : ")

display(name,id,batch,course)

'''

