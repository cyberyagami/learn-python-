#import pystyle
from pystyle import *
from geopy.distance import geodesic
print (Box.Lines('[+]space between city[+]'))
Write.Print("[+]  this program for space between city  [+]\n",Colors .blue_to_green,interval=0.1)
first_place = (36.21417,37.15333)
second_place = (33.51333,36.28889)  
dis =int(geodesic(first_place,second_place).km)
print(dis,'km')
input("enter any key to exit ....")