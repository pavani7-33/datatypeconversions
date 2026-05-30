Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatpe conversions
#int
int(8)
8
int(6.7)
6
int("hello")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("hello")
ValueError: invalid literal for int() with base 10: 'hello'
int(6+7j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(6+7j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
#float
float(5)
5.0
float(7.8)
7.8
float("hii")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("hii")
ValueError: could not convert string to float: 'hii'
float(5+8j)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float(5+8j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
>>> #string
>>> str(8)
'8'
>>> str(3.8)
'3.8'
>>> str("pavani")
'pavani'
>>> str(4+6j)
'(4+6j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> #complex
>>> complex(6)
(6+0j)
>>> complex(2.5j)
2.5j
>>> complex("munni")
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    complex("munni")
ValueError: complex() arg is a malformed string
>>> complex(4+6j)
(4+6j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> #bool
>>> bool(9)
True
>>> bool(9.8)
True
>>> bool("hii")
True
>>> bool(4+2j)
True
>>> bool(True)
True
>>> bool(False)
False
