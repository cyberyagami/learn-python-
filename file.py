
        
def progress():
    from pystyle import Box
    from tqdm import tqdm,tgrange
    import time 
    with tqdm(total=100)as pbar :
        for i in range(100):
            time.sleep(0.06)
            pbar.update(1)
    print(Box.Lines("hello king"))
