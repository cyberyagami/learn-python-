#import pystyle
from pystyle import *
print (Box.Lines('[+]login[+]'))
Write.Print("[+]  this program for Multiplication table [+]\n",Colors .blue_to_green,interval=0.1)
while True:
    number = int (Write.Input("[+] enter number : ",Colors.blue_to_green,interval=0.1))
    for i in range(11):
        print(f"{number} * {i} = {number*i} ")
   