import time
import matplotlib.pyplot as plt
from prettytable import PrettyTable
import sys

sys.setrecursionlimit(10000)

def count_paths_recursive(graph, current, destination):
    if current == destination:
        return 1
    
    total_paths = 0
    if current in graph:
        for neighbor in graph[current]:
            total_paths += count_paths_recursive(graph, neighbor, destination)
    return total_paths

def count_paths_iterative(graph, start, destination):
    stack = [start]
    total_paths = 0
    
    while stack:
        current = stack.pop()
        
        if current == destination:
            total_paths += 1
            continue
        
        if current in graph:
            for neighbor in graph[current]:
                stack.append(neighbor)
    return total_paths

jumlah_kota_list = []
recursive_times = []
iterative_times = []

def update_graph():
    plt.figure(figsize=(10, 6))
    plt.plot(jumlah_kota_list, recursive_times, label='Rekursif (Call Stack)', marker='o', color='red')
    plt.plot(jumlah_kota_list, iterative_times, label='Iteratif (Manual Stack)', marker='x', color='blue')
    plt.title('Perbandingan Waktu: Menghitung Rute Peta Digital')
    plt.xlabel('Jumlah Kota (Kompleksitas Peta)')
    plt.ylabel('Waktu Eksekusi (detik)')
    plt.legend()
    plt.grid(True)
    plt.show()

def print_execution_table():
    table = PrettyTable()
    table.field_names = ["Jml Kota", "Jalur Ditemukan", "Rekursif (s)", "Iteratif (s)"]
    for i in range(len(jumlah_kota_list)):
       
        table.add_row([
            jumlah_kota_list[i], 
            "Eksponensial", 
            format(recursive_times[i], '.6f'), 
            format(iterative_times[i], '.6f')
        ])
    print(table)

print("=== Simulasi Navigasi Peta Digital ===")
print("Note: Karena jalur tumbuh eksponensial, disarankan input N kecil (misal: 10 s/d 22).")

while True:
    try:
        input_n = input("\nMasukkan jumlah kota (N) atau '-1' keluar: ")
        n = int(input_n)
        
        if n == -1: break
        if n <= 1:
            print("Minimal butuh 2 kota (Awal & Akhir).")
            continue

        
        peta_navigasi = {}
        for i in range(n):
            neighbors = []
            if i + 1 < n: neighbors.append(i + 1)
            if i + 2 < n: neighbors.append(i + 2)
            peta_navigasi[i] = neighbors
        
        start_city = 0
        end_city = n - 1
        
        jumlah_kota_list.append(n)

        start_time = time.time()
        paths_rec = count_paths_recursive(peta_navigasi, start_city, end_city)
        rec_time = time.time() - start_time
        recursive_times.append(rec_time)

        start_time = time.time()
        paths_iter = count_paths_iterative(peta_navigasi, start_city, end_city)
        iter_time = time.time() - start_time
        iterative_times.append(iter_time)

        print(f"Total rute ditemukan: {paths_rec}")
        print_execution_table()
        update_graph()

    except ValueError:
        print("Input angka valid!")