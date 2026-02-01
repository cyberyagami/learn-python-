
from pystyle import *
print (Box.Lines('[+] calculator [+]'))
Write.Print("[+]  this program for calculator  [+]\n",Colors .blue_to_green,interval=0.1)
while True :
    number1 = int(Write.Input('\n[+] enteer first number : ',Colors .blue_to_green,interval=0.1))
    op = Write.Input('\n [+] enteer operation  : ',Colors .green_to_yellow,interval=0.1)
    number2 = int(Write.Input('\n [+] enteer other number : ',Colors .blue_to_green,interval=0.1))
    if op == "+":
        res=number1 + number2
        print(res)
    elif op =="-":
        res = number1 - number2
        print(res)
    elif op == "*":
        res= number2 * number1
        print(res)
    elif op=="/":
        res = number1 / number2 
        print(res)
    else:
        Write.Print("\n Error try againt ...",Colors.purple_to_red,interval=0.1)
    