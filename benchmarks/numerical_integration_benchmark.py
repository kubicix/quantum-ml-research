import timeit
import platform
import psutil
import numpy as np
from cpuinfo import get_cpu_info

# Sayisal entegrasyon algoritmalari
def trapezoidal_rule(f, a, b, n):
    h = (b - a) / n
    result = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        result += f(a + i * h)
    return h * result

def simpsons_rule(f, a, b, n):
    if n % 2 != 0:
        n += 1  # n cift sayi olmali
    h = (b - a) / n
    result = f(a) + f(b)
    for i in range(1, n, 2):
        result += 4 * f(a + i * h)
    for i in range(2, n-1, 2):
        result += 2 * f(a + i * h)
    return (h / 3) * result

# Test fonksiyonlari
def f1(x):
    return x**2  # x² fonksiyonu

def f2(x):
    return np.sin(x)  # sin(x) fonksiyonu

def f3(x):
    return np.exp(-x**2)  # e^(-x²) fonksiyonu (Gaussian)

# Cok sayida basit entegrasyon testi
def many_simple_integrations_test():
    # Cok sayida basit fonksiyonun entegrasyonu
    result = 0
    functions = [f1, f2, f3]
    a, b = 0, 1
    n = 5000  # Aralik sayisini arttirdim
    
    for _ in range(5000):  # Iterasyon sayisini arttirdim
        for f in functions:
            result += trapezoidal_rule(f, a, b, n)
    
    return result

# Karmasik fonksiyon entegrasyonu testi
def complex_integration_test():
    # Karmasik bir fonksiyonun entegrasyonu
    def complex_function(x):
        return np.sin(x**2) * np.exp(-x) / (1 + x**2) + np.cos(x) * np.log(1 + x**2)
    
    # Yuksek hassasiyet icin cok sayida aralik kullan
    n = 5000000  # Aralik sayisini arttirdim
    a, b = 0, 10
    return simpsons_rule(complex_function, a, b, n)

# Benchmark testi
def benchmark():
    complex_integration_time = timeit.timeit(lambda: complex_integration_test(), number=1)
    many_simple_integrations_time = timeit.timeit(lambda: many_simple_integrations_test(), number=1)

    # Sistem bilgilerini al
    cpu_info = get_cpu_info()
    system_info = {
        "Isletim Sistemi": f"{platform.system()} {platform.release()}",
        "Islemci Modeli": cpu_info['brand_raw'],
        "RAM": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
        "Karmasik Entegrasyon Suresi": f"{complex_integration_time:.5f} saniye",
        "Cok Sayida Basit Entegrasyon Suresi": f"{many_simple_integrations_time:.5f} saniye",
    }

    for key, value in system_info.items():
        print(f"{key}: {value}")

# Benchmark'i calistir
benchmark()

"""
Sayisal Entegrasyon Algoritmalari ve Performans Testi

Bu algoritmalar:
✅ Karmasik fonksiyonlarin sayisal entegrasyonu (Simpson kurali ile)
✅ Cok sayida basit fonksiyonun sayisal entegrasyonu (Yamuk kurali ile)
✅ psutil, platform, timeit kullanarak donanim performansini olcme

Algoritma Aciklamalari
🔹 Simpson Kurali (O(n) karmasiklik, n: aralik sayisi)

simpsons_rule() fonksiyonu, fonksiyonlari ikinci dereceden polinomlarla yaklastirarak entegre eder.
Bu yontem, yuksek hassasiyet gerektiren entegrasyonlar icin kullanilir.

🔹 Yamuk Kurali (O(n) karmasiklik)

trapezoidal_rule() fonksiyonu, fonksiyonlari dogru parcalariyla yaklastirarak entegre eder.
Bu yontem, basit ve hizli entegrasyonlar icin kullanilir.

Bu Benchmark'in Avantajlari
✅ Gercek Dunya Uygulamalari

Sayisal entegrasyon, fizik, muhendislik, finans ve istatistik alanlarinda yaygin olarak kullanilir.
✅ Agir Islem Gucu Gerektirir

Karmasik fonksiyonlarin entegrasyonu, CPU'nun hesaplama gucunu ve bellek erisimini test eder.
Cok sayida basit entegrasyon, CPU'nun tekrarlayan islemleri ne kadar hizli yapabildigini test eder.
✅ Farkli Bilgisayarlari Karsilastirmak icin Ideal

Eski ve yeni islemciler arasindaki performans farklarini net gosterir.
"""