# MIMD - Multiple Instruction Multiple Data

import multiprocessing

def hitung(data):
    total = sum(data)
    print("Data:", data, "Total:", total)

if __name__ == "__main__":
    
    print("MIMD - Parallel Computing")
    print("-------------------------")
    
    data1 = [1,2,3]
    data2 = [4,5,6]
    data3 = [7,8,9]
    
    p1 = multiprocessing.Process(target=hitung, args=(data1,))
    p2 = multiprocessing.Process(target=hitung, args=(data2,))
    p3 = multiprocessing.Process(target=hitung, args=(data3,))
    
    p1.start()
    p2.start()
    p3.start()
    
    p1.join()
    p2.join()
    p3.join()