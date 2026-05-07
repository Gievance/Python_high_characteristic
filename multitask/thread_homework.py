# 1.简述进程和线程的区别以及应用场景
'''
进程：是CPU分配资源的基本单位，
线程：是CPU调度资源的基本单位
由于CPython中GIL锁的存在，多进程适用于计算密集型任务
多线程适用于IO密集型任务
'''
import multiprocessing

# 2.什么是GIL锁
"""
GIL锁全程是全局解释器锁，是CPython特有的东西，能够使进程同一时刻只有一个线程在运行。
"""

# 3.手写单例模式
"""
import threading
class singleton:
    _instance = None
    lock = threading.RLock()
    def __new__(cls, *args, **kwargs):
        if cls._instance:
            return cls._instance
        with cls.lock:
            if cls._instance:
                return cls._instance
            cls._instance = object.__new__(cls)
            return cls._instance
"""
# data.txt文件中有10000条数据，为每100行数据创建一个线程，并在线程中把当前100条数据num列相加并打印
import threading
def task(row_list):
    row_list = [int(row.split()[-1]) for row in row_list]
    res = sum(row_list)
    return res

def run():
    with open('data.txt','r',encoding='utf-8') as file_object:
        file_content = file_object.readlines()
        row_list = []

        for line in file_content:
            row_list.append(line)
            if len(row_list) == 100:
                th = threading.Thread(target=task,args=(row_list,))
                th.start()
                row_list = []
        # 收尾最后的数据
        if row_list:
            th = threading.Thread(target=task,args=(row_list,))
            th.start()
