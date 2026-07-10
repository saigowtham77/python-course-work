Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
s=set()
s={1,2,3,4,5,6}
s
{1, 2, 3, 4, 5, 6}
s={0,9,8,7,6,12,34,4}
s
{0, 34, 4, 6, 7, 8, 9, 12}
34 in s
True
8 in s
True
20 in s
False
20 not in s
True
s=set
s=set()
s.add(1)
s.add(12.3)
s.add('str')
s.add(2+3j)
s.add((1,2,34))
s.add((1,2,34))
s
{1, (2+3j), 12.3, 'str', (1, 2, 34)}
s.add(False)
s
{False, 1, (2+3j), 12.3, 'str', (1, 2, 34)}
hash(10)
10
hash(1)
1
hash(42564)
42564
hash(432579896632)
432579896632
girls = {'kavitha','anuhya','chandini','alekya','sarayu'}
boys ={'madhav','bharath','vamsi','sairam','ravi'}
topper = {'madhav','sairam','adarsh'}
girls | boys
{'kavitha', 'alekya', 'vamsi', 'sairam', 'sarayu', 'bharath', 'ravi', 'chandini', 'anuhya', 'madhav'}
girls & boys
set()
boys | girls
{'kavitha', 'vamsi', 'alekya', 'sairam', 'sarayu', 'anuhya', 'ravi', 'chandini', 'bharath', 'madhav'}
toppers & boys
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    toppers & boys
NameError: name 'toppers' is not defined. Did you mean: 'topper'?
topper & boys
{'madhav', 'sairam'}
boys
{'ravi', 'vamsi', 'sairam', 'bharath', 'madhav'}
-
boys - topper
{'bharath', 'ravi', 'vamsi'}
{'madhav'}>=boys
False
{'madhav'}<=boys
True
a={1,2,3,4,5,6}
{1,2}<=a
True
{1,10,12,12}<=a
False
girls
{'kavitha', 'anuhya', 'alekya', 'chandini', 'sarayu'}
boys
{'ravi', 'vamsi', 'sairam', 'bharath', 'madhav'}
girls.isdisjiont(boys)
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    girls.isdisjiont(boys)
AttributeError: 'set' object has no attribute 'isdisjiont'. Did you mean: 'isdisjoint'?
boys.isdisjoint(toppers)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    boys.isdisjoint(toppers)
NameError: name 'toppers' is not defined. Did you mean: 'topper'?
girls.isdisjoint(boys)
True
boys.isdisjoint(topper)
False
girls.union(boys)
{'kavitha', 'alekya', 'vamsi', 'sairam', 'sarayu', 'bharath', 'ravi', 'chandini', 'anuhya', 'madhav'}
boys.add9'gowtham')
SyntaxError: unmatched ')'
boys.add('gowtham')
boys
{'ravi', 'vamsi', 'sairam', 'bharath', 'madhav', 'gowtham'}
boys.update({'nivas','srinu','jagadesh'})
boys
{'vamsi', 'nivas', 'sairam', 'jagadesh', 'ravi', 'bharath', 'madhav', 'gowtham', 'srinu'}
boys.pop()
'vamsi'
boys.pop()
'nivas'
boys.pop()
'sairam'
boys.remove('bharath')
boys
{'jagadesh', 'ravi', 'madhav', 'gowtham', 'srinu'}
boys.remove('ravi')
boys
{'jagadesh', 'madhav', 'gowtham', 'srinu'}
boys.remove('ravi')
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    boys.remove('ravi')
KeyError: 'ravi'
>>> boys.discard('ravi')
>>> boys.discard('madhav')
>>> boys
{'jagadesh', 'gowtham', 'srinu'}
>>> boysclear()
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    boysclear()
NameError: name 'boysclear' is not defined
>>> boys.clear()
>>> boys
set()
>>> boys = {'vamsi', 'nivas', 'sairam', 'jagadesh', 'ravi', 'bharath', 'madhav', 'gowtham', 'srinu'}
>>> boys
{'vamsi', 'nivas', 'sairam', 'jagadesh', 'ravi', 'bharath', 'madhav', 'gowtham', 'srinu'}
>>> f = frozenset({1,2,3,4,5,6})
>>> f
frozenset({1, 2, 3, 4, 5, 6})
>>> len(f)
6
>>> max(f)
6
>>> sum(f)
21
>>> sorted(boys)
['bharath', 'gowtham', 'jagadesh', 'madhav', 'nivas', 'ravi', 'sairam', 'srinu', 'vamsi']
