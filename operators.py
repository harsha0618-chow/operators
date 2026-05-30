Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operators
#arthematic
a=5
b=4
print(a+b)
9
print(a-b)
1
print(a*b)
20
print(a//b)
1
print(a/b)
1.25
print(a**b)
625
print(a%b )
1
#assignment
a=35
b=11
print(a+=b)
SyntaxError: invalid syntax
a+=b
print(a)
46
a-=3
print(a)
43
a*=3
print(a)
129
a//=4
print(a)
32
a/=4
print(a)
8.0
a**=4
print(a)
4096.0
a%=3
print(a)
1.0
b+=a
print(b)
12.0
b-=4
print(b)
8.0
b*=5
print(b)
40.0
b//=3
print(b)
13.0
b/=4
print(b)
3.25
b**=3
print(b)
34.328125
b%=5
print(b)
4.328125
#comparisons
a=5
b=4
a<b
False
a>ba<=b
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    a>ba<=b
NameError: name 'ba' is not defined. Did you mean: 'a'?
a<=b
False
a>=b
True
a!=b
True
a==b
False
a=5
b=5
a==b
True
#logical
a=7
b=4
a<b and b>a
False

a<=b and b>=a
False
a!=b and a==b
False
a<b and b<a
False
a>b and b>a
False
a<b or b<a
True
a>b or a<b
True
>>> a!=b or a==b
True
>>> not True
False
>>> not False
True
>>> #identify
>>> a=6
>>> if type(a) is int:
...     print("it is int")
... 
...     
it is int
>>> if type(a) is not int:
...     print("False")
... 
...     
>>> 
>>> 
>>> #membership
...     
>>> a=1,2,3,4,5,6,7,8,9,10
>>> if 10 in a:
...     print(10)
... 
...     
10
>>> if 20 in a:
...     print(20)
... 
...     
>>> 
>>> 
>>> if 20 not in a:
...     ptint(20)
... 
...     
Traceback (most recent call last):
  File "<pyshell#91>", line 2, in <module>
    ptint(20)
NameError: name 'ptint' is not defined. Did you mean: 'print'?
>>> if 20 not in a:
...     print(20)
... 
...     
20
