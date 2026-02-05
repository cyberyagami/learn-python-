#import pystyle
import speedtest
from pystyle import *
print (Box.Lines('[+] speedtset [+]'))
Write.Print("[+]  this program for Internet speed test [+]\n",Colors .blue_to_green,interval=0.1)
st = speedtest.Speedtest()
dst = st.download()
d = round(dst / (10**6),2)
ust=st.upload()
u = round(ust / (10**6),2)
Write.Print("[+]  net speed is  :  [+]\n",Colors .green_to_blue,interval=0.1)
print("your download speed is : ",d,' MB')
print("your upload speed is : ",u,' MB')

