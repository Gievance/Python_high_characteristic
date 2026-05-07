import time
import multiprocessing

def work(name):
    print(" work ",name)
    time.sleep(1)

if __name__ == "__main__":
    # 创建进程对象方式
    mps = []
    for i in range(5):
        mp = multiprocessing.Process(target=work,args=('workers'+ str(i),))
        mps.append(mp)

    for i in mps:
        i.start()

    for i in mps:
        i.join()