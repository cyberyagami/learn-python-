import datetime
from pystyle import *
print (Box.Lines('[+]login[+]'))
Write.Print("[+]  this program for login pge [+]\n",Colors .blue_to_green,interval=0.1)
birthday = Write.Input("[+]  enter your birthday [+]\n",Colors .blue_to_green,interval=0.1)
date_now = datetime.datetime.now()
year = date_now.year 
get = year - int(birthday)
Write.Print(f"[+]  your age is :{get} years old [+]\n",Colors .blue_to_green,interval=0.1)