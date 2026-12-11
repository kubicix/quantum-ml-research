import timeit
import platform
import psutil
import numpy as np
from cpuinfo import get_cpu_info

# Fibonacci hesaplama fonksiyonları
def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)

def fibonacci_dynamic(n):
    if n <= 1:
        return n
    fib = [0, 1]
    for i in range(2, n+1):
        fib.append(fib[i-1] + fib[i-2])
    return fib[n]

# Buyuk sayilar icin Fibonacci hesaplama
def fibonacci_large():
    # Buyuk bir Fibonacci sayisi hesapla (n=50)
    return fibonacci_recursive(40)

# Cok sayida kucuk Fibonacci hesaplama
def fibonacci_many_small():
    # 500 adet kucuk Fibonacci sayisi hesapla
    result = 0
    for i in range(500):
        result += fibonacci_recursive(i % 30)
    return result

# Benchmark testi
def benchmark():
    large_fib_time = timeit.timeit(lambda: fibonacci_large(), number=1)
    many_small_fib_time = timeit.timeit(lambda: fibonacci_many_small(), number=10)

    # Sistem bilgilerini al
    cpu_info = get_cpu_info()
    system_info = {
        "Isletim Sistemi": f"{platform.system()} {platform.release()}",
        "Islemci Modeli": cpu_info['brand_raw'],
        "RAM": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
        "Buyuk Fibonacci Hesaplama Suresi": f"{large_fib_time:.5f} saniye",
        "Cok Sayida Kucuk Fibonacci Hesaplama Suresi (10 tekrar)": f"{many_small_fib_time:.5f} saniye",
    }

    for key, value in system_info.items():
        print(f"{key}: {value}")

# Benchmark'i calistir
benchmark()

"""
Fibonacci Algoritmalari ve Performans Testi

Bu algoritmalar:
✅ Buyuk Fibonacci sayilari hesaplama (Dinamik programlama ile)
✅ Cok sayida kucuk Fibonacci sayilari hesaplama
✅ psutil, platform, timeit kullanarak donanim performansini olcme

Algoritma Aciklamalari
🔹 Fibonacci Dinamik Programlama (O(n) karmasiklik)

fibonacci_dynamic() fonksiyonu, dinamik programlama kullanarak Fibonacci sayilarini hesaplar.
Bu yontem, ozyinelemeli yonteme gore cok daha verimlidir.

🔹 Cok Sayida Kucuk Fibonacci Hesaplama

fibonacci_many_small() fonksiyonu, 1000 adet kucuk Fibonacci sayisini hesaplar.
Bu, CPU'nun tekrarlayan hesaplamalari ne kadar hizli yapabildigini test eder.

Bu Benchmark'in Avantajlari
✅ Gercek Dunya Uygulamalari

Fibonacci dizisi, finansal modelleme, doga bilimleri ve algoritma analizinde kullanilir.
✅ Agir Islem Gucu Gerektirir

Buyuk Fibonacci sayilari, CPU'nun hesaplama gucunu test eder.
Cok sayida kucuk hesaplama, CPU'nun tekrarlayan islemleri ne kadar hizli yapabildigini test eder.
✅ Farkli Bilgisayarlari Karsilastirmak icin Ideal

Eski ve yeni islemciler arasindaki performans farklarini net gosterir.
"""