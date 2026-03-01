# SIMD - Parallel Computing
# satu instruksi, banyak data

import multiprocessing

def kali_dua(x):
    return x * 2

if __name__ == "__main__":
    
    print("SIMD - Parallel Computing")
    print("-------------------------")
    
    data = [1,2,3,4,5]
    
    with multiprocessing.Pool() as pool:
        hasil = pool.map(kali_dua, data)
    
    print("Data asli :", data)
    print("Hasil x2  :", hasil)