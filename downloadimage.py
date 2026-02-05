try :  
    import urllib.request
    from pystyle import *
except Exception as f :
    print(f)
print (Box.Lines('[+]login[+]'))
Write.Print("[+]  this program for download image  [+]\n",Colors .blue_to_green,interval=0.1)
url = Write.Input("[+]  enter image url [+]\n",Colors .blue_to_green,interval=0.1)
name = Write.Input("[+]  enter image name [+]\n",Colors .blue_to_green,interval=0.1)
urllib.request.urlretrieve(url ,"D:\\Downloads\\hollow\\"+name+".jpg")
input("the image is saved to ")
