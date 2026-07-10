Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
t=()
t=tuple()
type()
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    type()
TypeError: type() takes 1 or 3 arguments
type(t)
<class 'tuple'>
t=(1,2,3,4,5)
t
(1, 2, 3, 4, 5)
t=(1)
t
1
t=(1,)
t
(1,)
t=(1,2,3,4,5)
t
(1, 2, 3, 4, 5)
t=(1,1,1,)
(1,2,3,)+(3,4,5)
(1, 2, 3, 3, 4, 5)
(1,2,3)*3
(1, 2, 3, 1, 2, 3, 1, 2, 3)
t
(1, 1, 1)
t=(1,2,3,4,5,6,7,8,9)
t[2]
3
t[3]
4
t[-2]
8
t
(1, 2, 3, 4, 5, 6, 7, 8, 9)
t[:4]
(1, 2, 3, 4)
t[6:9]
(7, 8, 9)
t[::-1]
(9, 8, 7, 6, 5, 4, 3, 2, 1)
t[-1:-5:-1]
(9, 8, 7, 6)
t
(1, 2, 3, 4, 5, 6, 7, 8, 9)
8 in t
True
9 in t
True
11 in t
False
2 in t
True
2 not in t
False
t
(1, 2, 3, 4, 5, 6, 7, 8, 9)
t.index(3)
2
t.count(6)
1
sorted(t)
[1, 2, 3, 4, 5, 6, 7, 8, 9]
max(t)
9
min(t)
1
sum(t)
45
len(t)
9
any((1,2,3,4))
True
any((1,0))
True
all((1,0))
False
a,b,c=(1,2,3)
a
1
b
2
c
3
a=(1,2,3,4)
a
(1, 2, 3, 4)
w,x,y,z=a
w
1
>>> x
2
>>> y
3
>>> z
4
>>> t=(1,12.3,"string",[1,2,3],(1,2,3),{1,2,3},{1:1,2:2,3:3},false,none)
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    t=(1,12.3,"string",[1,2,3],(1,2,3),{1,2,3},{1:1,2:2,3:3},false,none)
NameError: name 'false' is not defined. Did you mean: 'False'?
>>> t=(1,12.3,"string",[1,2,3],(1,2,3),{1,2,3},{1:1,2:2,3:3},false,none)
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    t=(1,12.3,"string",[1,2,3],(1,2,3),{1,2,3},{1:1,2:2,3:3},false,none)
NameError: name 'false' is not defined. Did you mean: 'False'?
>>> t[0]
1
>>> t[0]=12
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    t[0]=12
TypeError: 'tuple' object does not support item assignment
>>> t[3]
4
>>> t[3].append(12)
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    t[3].append(12)
AttributeError: 'int' object has no attribute 'append'
