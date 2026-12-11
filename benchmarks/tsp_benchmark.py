import timeit
import platform
import psutil
import random
from functools import lru_cache

# İsteğe bağlı: Daha detaylı işlemci bilgisi için cpuinfo kullan
try:
    from cpuinfo import get_cpu_info
    cpu_brand = get_cpu_info()['brand_raw']
except ImportError:
    cpu_brand = platform.processor()

def generate_distance_matrix(n, seed=None):
    """
    n şehir için rastgele bir mesafe matrisi oluşturur.
    Aynı şehir için mesafe 0, diğerleri 1-100 arası rastgele tamsayı.
    """
    if seed is not None:
        random.seed(seed)
    matrix = [[0 if i == j else random.randint(1, 100) for j in range(n)] for i in range(n)]
    return matrix

def tsp_dp(distance):
    """
    Gezgin Satıcı Problemi (TSP) için dinamik programlama (DP) ve bitmasking ile çözüm.
    
    distance: n x n mesafe matrisi.
    Döndürülen değer, minimum tur maliyetidir.
    """
    n = len(distance)
    ALL_VISITED = (1 << n) - 1  # Tüm şehirler ziyaret edildiğinde oluşan bitmask

    @lru_cache(maxsize=None)
    def dp(mask, pos):
        # Eğer tüm şehirler ziyaret edildiyse, başlangıca dön ve mesafeyi ekle.
        if mask == ALL_VISITED:
            return distance[pos][0]
        ans = float('inf')
        # Henüz ziyaret edilmemiş her şehir için deneme yap
        for city in range(n):
            if mask & (1 << city) == 0:
                new_mask = mask | (1 << city)
                ans = min(ans, distance[pos][city] + dp(new_mask, city))
        return ans

    return dp(1, 0)  # İlk şehir (0) ziyaret edildi olarak başla

def benchmark():
    # Şehir sayısını ayarla: Bu algoritma 2^n büyüme gösterir, 12 şehir iyi bir denge olabilir.
    n_cities = 12
    distance_matrix = generate_distance_matrix(n_cities, seed=42)
    
    # timeit ile TSP algoritmasının çalışma süresini ölç
    tsp_time = timeit.timeit(lambda: tsp_dp(distance_matrix), number=1)
    tsp_result = tsp_dp(distance_matrix)
    
    # Sistem bilgilerini al
    system_info = {
        "Isletim Sistemi": f"{platform.system()} {platform.release()}",
        "Islemci Modeli": cpu_brand,
        "RAM": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
        "TSP Minimum Maliyet": tsp_result,
        "TSP Cozum Suresi": f"{tsp_time:.5f} saniye"
    }
    
    for key, value in system_info.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    benchmark()



"""
Aşağıda, NP-zor problemlerden biri olan Gezgin Satıcı Problemi (TSP) için dinamik programlama ve bitmasking yöntemiyle hazırlanmış bir algoritma örneği bulabilirsin. Bu kod, aşağıdaki özellikleri içeriyor:

TSP Algoritması (DP + Bitmasking): Küçük şehir sayıları için (örneğin 12 şehir) uygulanabilen, fakat hesaplama olarak zorlayıcı olan bir algoritma.
Zaman Ölçümü: timeit modülü ile algoritmanın çalışma süresini ölçüyor.
Sistem Bilgileri: psutil ve platform (ve tercihe bağlı olarak cpuinfo) kullanılarak işletim sistemi, işlemci modeli ve RAM bilgilerini getiriyor.
Rastgele Mesafe Matrisi: Belirlenen şehir sayısı için rastgele oluşturulmuş mesafe matrisiyle TSP problemi çözülüyor.
Aşağıdaki kodu her bilgisayarda çalıştırarak, farklı sistemlerdeki hesaplama gücü ve hız farklarını gözlemleyebilirsin.


Kodun Açıklaması
Mesafe Matrisi Oluşturma:
generate_distance_matrix fonksiyonu, belirlediğin şehir sayısı kadar (örnekte 12) şehir için 0 ile 100 arasında rastgele değerlerden oluşan bir mesafe matrisi oluşturuyor.

TSP Algoritması (DP + Bitmasking):
tsp_dp fonksiyonu, tüm şehirleri ziyaret edip başlangıç noktasına dönmeyi amaçlayan, minimum toplam mesafe maliyetini hesaplıyor. Bu algoritma, ziyaret edilen şehirleri bir bitmask ile takip edip, LRU cache sayesinde tekrar eden hesaplamaları önlüyor.

Performans Ölçümü:
timeit modülü kullanılarak algoritmanın çalışma süresi ölçülüyor.

Sistem Bilgileri:
psutil ve platform kullanılarak, işletim sistemi, RAM ve işlemci modeli bilgileri (detaylı işlemci bilgisi için cpuinfo tercih edilebilir) elde ediliyor.

"""