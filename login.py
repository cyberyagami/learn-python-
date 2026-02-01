#login 
#import pystyle

from pystyle import *
print (Box.Lines('[+]login[+]'))
Write.Print("[+]  this program for login pge [+]\n",Colors .blue_to_green,interval=0.1)
Write.Print("[+]  enter your username and password [+]\n",Colors .blue_to_green,interval=0.1)
while True:
    username=Write.Input('\n enter you username : ',Colors.purple_to_red,interval=0.1)
    password=Write.Input('enter you password : ',Colors.purple_to_red,interval=0.1)
    if username == 'admin' and password == '12345678':
        from file import progress
        progress()
        print (Box.Lines('[+] welcome [+]'))
        Write.Input("enter any key to exit ...  : \n",Colors.blue_to_green,interval=0.1)
    else:
        Write.Print("ERROR try again ... \n",Colors.purple_to_red,interval=0.1)
