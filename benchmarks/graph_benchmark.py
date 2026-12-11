import timeit
import platform
import psutil
import numpy as np
from cpuinfo import get_cpu_info

# Graf algoritmalari
def dijkstra(graph, start):
    n = len(graph)
    dist = [float('inf')] * n
    dist[start] = 0
    visited = [False] * n
    
    for _ in range(n):
        # En kucuk mesafeli ziyaret edilmemis dugumu bul
        min_dist = float('inf')
        u = -1
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                u = i
        
        if u == -1:
            break
            
        visited[u] = True
        
        # Komsu dugumlerin mesafelerini guncelle
        for v in range(n):
            if (not visited[v] and graph[u][v] > 0 and 
                dist[u] + graph[u][v] < dist[v]):
                dist[v] = dist[u] + graph[u][v]
    
    return dist

def floyd_warshall(graph):
    n = len(graph)
    dist = [[float('inf') for _ in range(n)] for _ in range(n)]
    
    # Baslangic mesafelerini ayarla
    for i in range(n):
        for j in range(n):
            if i == j:
                dist[i][j] = 0
            elif graph[i][j] != 0:
                dist[i][j] = graph[i][j]
    
    # Floyd-Warshall algoritmasi
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    
    return dist

# Buyuk graf testi
def large_graph_test():
    # 500 dugumlu yogun bir graf olustur
    n = 500
    graph = np.random.randint(0, 100, (n, n))
    # Kendi kendine baglantilari sifirla
    for i in range(n):
        graph[i][i] = 0
    # Dijkstra algoritmasini calistir
    return dijkstra(graph, 0)

# Cok sayida kucuk graf testi
def many_small_graphs_test():
    # 1000 adet 50 dugumlu graf olustur ve Floyd-Warshall algoritmasini calistir
    result = 0
    for _ in range(1000):
        n = 50
        graph = np.random.randint(0, 100, (n, n))
        # Kendi kendine baglantilari sifirla
        for i in range(n):
            graph[i][i] = 0
        # Floyd-Warshall algoritmasini calistir
        dist = floyd_warshall(graph)
        result += dist[0][1]  # Sadece bir mesafeyi topla (islem yapildigini dogrulamak icin)
    return result

# Benchmark testi
def benchmark():
    large_graph_time = timeit.timeit(lambda: large_graph_test(), number=1)
    many_small_graphs_time = timeit.timeit(lambda: many_small_graphs_test(), number=1)

    # Sistem bilgilerini al
    cpu_info = get_cpu_info()
    system_info = {
        "Isletim Sistemi": f"{platform.system()} {platform.release()}",
        "Islemci Modeli": cpu_info['brand_raw'],
        "RAM": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
        "Buyuk Graf Algoritmasi Suresi": f"{large_graph_time:.5f} saniye",
        "Cok Sayida Kucuk Graf Algoritmasi Suresi": f"{many_small_graphs_time:.5f} saniye",
    }

    for key, value in system_info.items():
        print(f"{key}: {value}")

# Benchmark'i calistir
benchmark()

"""
Graf Algoritmalari ve Performans Testi

Bu algoritmalar:
✅ Buyuk graflarda en kisa yol hesaplama (Dijkstra algoritmasi ile)
✅ Cok sayida kucuk grafta en kisa yol hesaplama (Floyd-Warshall algoritmasi ile)
✅ psutil, platform, timeit kullanarak donanim performansini olcme

Algoritma Aciklamalari
🔹 Dijkstra Algoritmasi (O(V²) karmasiklik, V: dugum sayisi)

dijkstra() fonksiyonu, bir graftaki bir dugumden diger tum dugumlere olan en kisa yollari hesaplar.
Bu algoritma, buyuk graflar icin kullanilir.

🔹 Floyd-Warshall Algoritmasi (O(V³) karmasiklik)

floyd_warshall() fonksiyonu, bir graftaki tum dugum ciftleri arasindaki en kisa yollari hesaplar.
Bu algoritma, negatif agirlikli kenarlari da destekler.

Bu Benchmark'in Avantajlari
✅ Gercek Dunya Uygulamalari

Graf algoritmalari, navigasyon sistemleri, ag optimizasyonu ve sosyal ag analizinde kullanilir.
✅ Agir Islem Gucu Gerektirir

Buyuk graflarda en kisa yol hesaplama, CPU'nun hesaplama gucunu ve bellek erisimini test eder.
Cok sayida kucuk grafta en kisa yol hesaplama, CPU'nun tekrarlayan islemleri ne kadar hizli yapabildigini test eder.
✅ Farkli Bilgisayarlari Karsilastirmak icin Ideal

Eski ve yeni islemciler arasindaki performans farklarini net gosterir.
""" 