import timeit
import platform
import psutil
import numpy as np
from cpuinfo import get_cpu_info

# Rastgele büyük bir matris oluştur
MATRIX_SIZE = 512  # 512x512 boyutunda büyük matrisler
matrix_a = np.random.rand(MATRIX_SIZE, MATRIX_SIZE)
matrix_b = np.random.rand(MATRIX_SIZE, MATRIX_SIZE)

# Matris çarpma fonksiyonu (Naive yöntem, O(n³) karmaşıklık)
def matrix_multiplication():
    result = np.zeros((MATRIX_SIZE, MATRIX_SIZE))
    for i in range(MATRIX_SIZE):
        for j in range(MATRIX_SIZE):
            for k in range(MATRIX_SIZE):
                result[i][j] += matrix_a[i][k] * matrix_b[k][j]
    return result

# Hızlı Fourier Transform (FFT) - Spektral analiz
def fast_fourier_transform():
    data = np.random.rand(2**16)  # 65,536 uzunluğunda veri kümesi
    return np.fft.fft(data)

# Benchmark testi
def benchmark():
    matmul_time = timeit.timeit(lambda: matrix_multiplication(), number=1)
    fft_time = timeit.timeit(lambda: fast_fourier_transform(), number=10)

    # Sistem bilgilerini al
    cpu_info = get_cpu_info()
    system_info = {
        "Isletim Sistemi": f"{platform.system()} {platform.release()}",
        "Islemci Modeli": cpu_info['brand_raw'],
        "RAM": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
        "Matris Carpimi Suresi": f"{matmul_time:.5f} saniye",
        "FFT Suresi (10 tekrar)": f"{fft_time:.5f} saniye",
    }

    for key, value in system_info.items():
        print(f"{key}: {value}")

# Benchmark'ı çalıştır
benchmark()



"""
Matrix Multiplication (Matris Çarpımı) ve Fast Fourier Transform (FFT) gibi zorlayıcı işlemler.

Bu algoritmalar:
✅ Büyük matris çarpımları (O(n³) karmaşıklık)
✅ Hızlı Fourier Dönüşümü (FFT) ile karmaşık sayılar ve sinyallerin analizi
✅ psutil, platform, timeit kullanarak donanım performansını ölçme

Algoritma Açıklamaları
🔹 Matris Çarpımı (O(n³))

matrix_multiplication() fonksiyonu, 512x512 boyutunda iki matrisi klasik yöntemle çarpıyor.
Naive yöntem kullanılıyor, yani her eleman için 3 iç içe döngü var.
🔹 Hızlı Fourier Dönüşümü (FFT, O(n log n))

fast_fourier_transform() fonksiyonu 65,536 elemanlı bir dizinin spektral dönüşümünü yapıyor.
FFT, sinyalleri frekans bileşenlerine ayırmada kullanılır.


Bu Benchmark'ın Avantajları
✅ Gerçek Dünya Uygulamaları

Matris çarpımı, makine öğrenimi ve grafik işlemleri gibi alanlarda kullanılır.
FFT, ses işleme, sinyal analizi ve kriptografi gibi alanlarda kullanılır.
✅ Ağır İşlem Gücü Gerektirir

Matris çarpımı, CPU ve bellek erişimini test eder.
FFT, SIMD (AVX) komut setlerini test eder.
✅ Farklı Bilgisayarları Karşılaştırmak için İdeal

Eski ve yeni işlemciler arasındaki performans farklarını net gösterir.

"""