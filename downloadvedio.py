try :  
    import pytube
    from pystyle import *
except Exception as f :
    print(f)
print (Box.Lines('[+]login[+]'))
Write.Print("[+]  this program for download image  [+]\n",Colors .blue_to_green,interval=0.1)
url = Write.Input("[+]  enter image url [+]\n",Colors .blue_to_green,interval=0.1)
place = Write.Input("[+]  enter image place[+]\n",Colors .blue_to_green,interval=0.1)
pytube.YouTube(url).streams.get_highest_resolution().download(place)

input("the image is saved to ")
