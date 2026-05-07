import threading
import time

def work(msg):
    print(msg)
    time.sleep(1)  # 模拟工作


if __name__ == '__main__':
    # 多线程模拟工作
    start = time.time()

    threads = []
    for i in range(5):
        th = threading.Thread(target=work,args=['Working'+str(i)])
        threads.append(th)

    # 启动线程
    for th in threads:
        th.start()

    # 阻塞
    for th in threads:
        th.join()

    end = time.time()
    print(end-start)
