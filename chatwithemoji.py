import emoji 
import random
from pystyle import *
print (Box.Lines('[+] chatbot [+]'))
Write.Print("[+]  this program is chat bot [+]\n",Colors .blue_to_green,interval=0.1)
chat = Write.Input("[+]  enter your message[+]\n",Colors .blue_to_green,interval=0.1)
    
e1=emoji.emojize(":green_heart:")
e2=emoji.emojize(":red_heart:")
e3=emoji.emojize(":blue_heart:")
e4=emoji.emojize(":black_heart:")
e5=emoji.emojize(":yellow_heart:")
e6=emoji.emojize(":purple_heart:")
emojii=[e1,e2,e3,e4,e5,e6]
hi =["hi","hello","welcome","ohayou","mar7aba","mnawr"]
name=["islam","yagami","the best","isso"]
favoanime=["one pecie is the best","i love death note ","naruto is the best "]
clube_fotball=["i love real madrid ","madrid ynada masss","hala madrid ynada mass",'hala madrid',"wa9afna i7traman lihada lkayan b3iz w fa5ri w si7ri 7lal anati l6ayrika hadaa mohaal kala w kala w ana al 'real' "]

if chat == "hello":
    anser = random.choice(hi)
    enser_emo=random.choice(emojii)
    print(anser,enser_emo)
    input("enter any key to exit ....")
elif chat == "what your name":
    anser = random.choice(name)
    enser_emo=random.choice(emojii)
    print(anser,enser_emo)
    input("enter any key to exit ....")
elif chat == "what is favorite club":
    anser = random.choice(clube_fotball)
    enser_emo=random.choice(emojii)
    print(anser,enser_emo)
    input("enter any key to exit ....")
elif chat == "what is favorite anime":
    anser = random.choice(favoanime)
    enser_emo=random.choice(emojii)
    print(anser,enser_emo)
    input("enter any key to exit ....")
else :
    print(emoji.emojize("sorry :broken_heart:"))
    input("enter any key to exit ....")
       



  
