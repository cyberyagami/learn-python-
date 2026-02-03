from pystyle import *
import requests
from bs4 import BeautifulSoup as bs 
print (Box.Lines('[+] speedtset [+]'))
Write.Print("[+]  this program TO find out prayer times [+]\n",Colors .blue_to_green,interval=0.1)
#ua is user agent : يستعمل لزيارة الرابط بدل البوتت وتجنب الحظر 
ua ='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36'
#r : ارسال طلب الى الموقع وحفظ امر اراساله في متغير بفضل مكتبة requests 
r = requests.get("https://timesprayer.com/en/prayer-times-in-algiers.html")
#soup  : باستعمال مكتبة bs4 نحصل على الكود ال html ونحفظه في المتغير 
soup=bs(r.content,'html.parser')
for i in range(1,7):
    #نبحث عن الكلاسات والوسوم المهم ونقوم بطباعاتها 
    a1=soup.find(class_ ='prayertable').find_all('tr')[i].text
    Write.Print(f"{a1}\n ",Colors.blue_to_green,interval=0.2)
input("enter any key to exit ... ")
