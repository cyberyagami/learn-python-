#import pystyle
#from pyshorteners import *
import pyshorteners as short
from pystyle import *
print (Box.Lines('[+] link [+]'))
Write.Print("[+]  this program for short link [+]\n",Colors .blue_to_green,interval=0.1)
url = Write.Input('enter you url for short : ',Colors.blue_to_green,interval=0.1)
sh = short.Shortener()
Write.Print(sh.tinyurl.short(url),Colors.green,interval=0.07)
input("\n enter any key ti exit ....")
