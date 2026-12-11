import timeit
import platform
import psutil
import numpy as np
from cpuinfo import get_cpu_info

# Siralama algoritmalari
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# Buyuk dizi siralama testi
def sort_large_array():
    # 100,000 elemanli rastgele dizi olustur
    arr = np.random.randint(1, 1000000, 100000).tolist()
    return quick_sort(arr)

# Cok sayida kucuk dizi siralama testi
def sort_many_small_arrays():
    # 1000 adet 1000 elemanli dizi olustur ve sirala
    result = 0
    for _ in range(1000):
        arr = np.random.randint(1, 10000, 1000).tolist()
        sorted_arr = bubble_sort(arr)
        result += sorted_arr[0]  # Sadece ilk elemani topla (islem yapildigini dogrulamak icin)
    return result

# Benchmark testi
def benchmark():
    large_sort_time = timeit.timeit(lambda: sort_large_array(), number=1)
    many_small_sort_time = timeit.timeit(lambda: sort_many_small_arrays(), number=1)

    # Sistem bilgilerini al
    cpu_info = get_cpu_info()
    system_info = {
        "Isletim Sistemi": f"{platform.system()} {platform.release()}",
        "Islemci Modeli": cpu_info['brand_raw'],
        "RAM": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
        "Buyuk Dizi Siralama Suresi": f"{large_sort_time:.5f} saniye",
        "Cok Sayida Kucuk Dizi Siralama Suresi": f"{many_small_sort_time:.5f} saniye",
    }

    for key, value in system_info.items():
        print(f"{key}: {value}")

# Benchmark'i calistir
benchmark()

"""
Siralama Algoritmalari ve Performans Testi

Bu algoritmalar:
✅ Buyuk dizileri siralama (Hizli siralama ile)
✅ Cok sayida kucuk diziyi siralama (Kabarcik siralama ile)
✅ psutil, platform, timeit kullanarak donanim performansini olcme

Algoritma Aciklamalari
🔹 Hizli Siralama (Quick Sort, O(n log n) ortalama karmasiklik)

quick_sort() fonksiyonu, bol ve yonet stratejisi kullanarak dizileri siralar.
Bu yontem, buyuk diziler icin cok verimlidir.

🔹 Kabarcik Siralama (Bubble Sort, O(n²) karmasiklik)

bubble_sort() fonksiyonu, basit ama verimsiz bir siralama algoritmasidir.
Kucuk diziler icin kullanilir, ancak buyuk diziler icin cok yavastir.

Bu Benchmark'in Avantajlari
✅ Gercek Dunya Uygulamalari

Siralama algoritmalari, veri analizi, veritabani islemleri ve arama algoritmalarinda kullanilir.
✅ Agir Islem Gucu Gerektirir

Buyuk dizileri siralama, CPU'nun hesaplama gucunu ve bellek erisimini test eder.
Cok sayida kucuk diziyi siralama, CPU'nun tekrarlayan islemleri ne kadar hizli yapabildigini test eder.
✅ Farkli Bilgisayarlari Karsilastirmak icin Ideal

Eski ve yeni islemciler arasindaki performans farklarini net gosterir.
""" 