'''
import os
import shutil

#os.mkdir('sample')
#os.rmdir('sample')

#os.makedirs('sample/demo')
shutil.rmtree('sample')


import os

os.mkdir('sample')

import os

#os.mkdir('sample')
os.rmdir('sample')

import os

#os.mkdir('sample')
#os.rmdir('sample')
os.makedirs('sample/demo')

import os
import shutil

#os.mkdir('sample')
#os.rmdir('sample')

#os.makedirs('sample/demo')
shutil.rmtree('sample')


import os
import shutil

#os.mkdir('sample')
#os.rmdir('sample')

#os.makedirs('sample/demo')
#shutil.rmtree('sample')

os.mkdir('sample')
path = os.path.join('sample','demo.txt')
with open(path,'w+') as file:
    file.write("sample thing")
    file.seek(0)
    print(file.read())

import os
import shutil

print(os.path.exists('sample'))
print(os.listdir('.'))

import os
import shutil

print(os.listdir('.'))

os.chdir('../')

print(os.listdir('.'))

import os
import shutil

print(os.path.getsize('demo.py'))
print(os.path.abspath('demo.py'))


import re

pattern = r'[a-z]'
text = 'codegnan python version 3.11.4'

res = re.match(pattern,text)

print(res.group() if res else "Pattern not found")


import re

pattern = r'[0-9]'
text = '23456 codegnan python version 3.11.4'

res = re.search(pattern,text)

print(res.group() if res else "Pattern not found")


import re

pattern = r'[a-z]'
text = '23456 codegnan python version 3.11.4'

res = re.findall(pattern,text)

print(res)

#print(res.group() if res else "Pattern not found")


import re

pattern = r'[a-z]'
text = '23456 codegnan python version 3.11.4'

res = re.finditer(pattern,text)

for i in res:
    print(i.group(),i.start())

#print(res)
#print(res.group() if res else "Pattern not found")


import re

pattern = r'[0-9]{10}'
text = '9876543210'

res = re.fullmatch(pattern,text)

#for i in res:
 #  print(i.group(),i.start())

#print(res)
print(res.group() if res else "Pattern not found")


import re

pattern = r'[@#$%^&]'
text = 'int@float#str$list%float^tuple&dict'

res = re.split(pattern,text)

#for i in res:
 #  print(i.group(),i.start())

print(res)
#print(res.group() if res else "Pattern not found")


import re

pattern = r'[@#$%^&]'
text = 'abc 12 def 45 efg 89 xyz 32 pqr 98'

res = re.sub(pattern,'*',text)

#for i in res:
 #  print(i.group(),i.start())

print(res)
#p
print(res.group() if res else "Pattern not found")


import re

pattern = r'[0-9]'
text = 'abc 12 def 45 efg 89 xyz 32 pqr 98'
res = re.sub(pattern,'*',text)
print(res)


import re

pattern = r'[0-9][2]'
text = 'abc 12 def 45 efg 89 xyz 32 pqr 98'

res = re.sub(pattern,'*',text)

print(res)



import re

pattern = r'c.t'
text = 'cat cot cmt c#t c%t C%T'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'[6-9]'
text = '9876543210'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'\.py$'
text = 'main.py'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'to*'
text = 't to too tooo toooo tooooo'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'to+'
text = 't to too tooo toooo tooooo'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'to?'
text = 't to too tooo toooo tooooo'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'[a-z]{}'
text = 'abcd abc abderf abdecsss'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'[a-z]{4}'
text = 'abcd abc abderf abdecsss'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'[a-z]{4,6}'
text = 'abcd abc abderf abdecsss'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'(abc)'
text = 'abcd abc abderf abdecsss'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'^0|\+91'
text = '+9187655432'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'\d{2}\b'
text = 'a 12 b 13 c 14 d 15 e 16 f 18'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'\s'
text = 'a 12 b 13 c 14 d 15 e 16 f 18'

res = re.findall(pattern,text)

print(res)


import re

pattern = r'\S'
text = 'a 12 b 13 c 14 d 15 e 16 f 18'

res = re.findall(pattern,text)

print(res)
       

import re

pattern = r'\w'
text = 'a 12 b 13 c 14 d 15 e 16 f 18'

res = re.findall(pattern,text)

print(res)
       
'''
import re

pattern = r'\W'
text = 'a 12 b 13 c 14 d 15 e 16 f 18'

res = re.findall(pattern,text)

print(res)
