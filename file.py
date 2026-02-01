
        
def progress():
    from tqdm import tqdm,tgrange
    import time 
    with tqdm(total=100)as pbar :
        for i in range(100):
            time.sleep(0.06)
            pbar.update(1)
    print("hello king")
print("enter you password : ")
import getpass
password=getpass.getpass("enter your password : ")
if password=="2017":
    print("welcome")
    progress()
else:
    print ("not found ....")    