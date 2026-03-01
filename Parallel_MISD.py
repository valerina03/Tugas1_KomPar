# MISD - Multiple Instruction Single Data

import multiprocessing

def tambah(x):
    print("Tambah 10:", x+10)

def kali(x):
    print("Kali 2:", x*2)

def kurang(x):
    print("Kurang 5:", x-5)

if __name__ == "__main__":
    
    print("MISD - Parallel Computing")
    print("-------------------------")
    
    data = 10
    
    p1 = multiprocessing.Process(target=tambah, args=(data,))
    p2 = multiprocessing.Process(target=kali, args=(data,))
    p3 = multiprocessing.Process(target=kurang, args=(data,))
    
    p1.start()
    p2.start()
    p3.start()
    
    p1.join()
    p2.join()
    p3.join()