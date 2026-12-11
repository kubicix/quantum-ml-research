import timeit
import platform
import psutil
import random
from cpuinfo import get_cpu_info

# Merge Sort
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1

# Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# Rastgele büyük bir liste oluştur
ARRAY_SIZE = 10**5  # 100,000 elemanlı rastgele bir dizi
random_array = [random.randint(0, 10**6) for _ in range(ARRAY_SIZE)]

# Benchmark testi
def benchmark():
    # Kopyalarını al, çünkü sıralama algoritmaları diziyi değiştirir
    arr1 = random_array.copy()
    arr2 = random_array.copy()

    merge_sort_time = timeit.timeit(lambda: merge_sort(arr1), number=1)
    quick_sort_time = timeit.timeit(lambda: quick_sort(arr2), number=1)

    cpu_info = get_cpu_info()
    # Sistem bilgilerini al
    system_info = {
        "Isletim Sistemi": f"{platform.system()} {platform.release()}",
        "Islemci Modeli": cpu_info['brand_raw'],  # Gercek islemci adi
        "RAM": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
        "Merge Sort Suresi": f"{merge_sort_time:.5f} saniye",
        "Quick Sort Suresi": f"{quick_sort_time:.5f} saniye",
    }

    for key, value in system_info.items():
        print(f"{key}: {value}")

# Benchmark'ı çalıştır
benchmark()
