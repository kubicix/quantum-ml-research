import timeit
import platform
import psutil

def test_function():
    total = 0
    for i in range(10**7):  
        total += i
    return total

def benchmark():
    execution_time = timeit.timeit(test_function, number=1)

    print(f"Isletim Sistemi: {platform.system()} {platform.release()}")
    print(f"Islemci: {platform.processor()}")
    print(f"RAM: {round(psutil.virtual_memory().total / (1024**3), 2)} GB")
    print(f"Test Suresi: {execution_time:.5f} saniye")

benchmark()
