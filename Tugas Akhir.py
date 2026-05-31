import os

# ==========================================
# 1. STRUKTUR DATA GRAPH (MENU 1)
# ==========================================
# Menggunakan Adjacency List (Dictionary)
# Custom Data Awal: Kota Hub mengandung 3 huruf pertama nama depan ("Sen" -> Sentolo)
graph = {
    "Sentolo": {},
    "Yogyakarta": {},
    "Jakarta": {},
    "Bandung": {}
}

# Inisialisasi rute default (Weighted Undirected Graph)
def init_default_routes():
    routes = [
        ("Sentolo", "Yogyakarta", 15),
        ("Yogyakarta", "Jakarta", 560),
        ("Jakarta", "Bandung", 150),
        ("Yogyakarta", "Bandung", 400)
    ]
    for u, v, w in routes:
        graph[u][v] = w
        graph[v][u] = w

init_default_routes()

# ==========================================
# 2. STRUKTUR DATA BINARY SEARCH TREE (MENU 2)
# ==========================================
class BSTNode:
    def __init__(self, no_resi, nama_pengirim, kota_asal, kota_tujuan, berat, biaya):
        self.no_resi = no_resi          # KEY BST (4 digit unik)
        self.nama_pengirim = nama_pengirim
        self.kota_asal = kota_asal
        self.kota_tujuan = kota_tujuan
        self.berat = berat
        self.biaya = biaya
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, no_resi, nama_pengirim, kota_asal, kota_tujuan, berat, biaya):
        new_node = BSTNode(no_resi, nama_pengirim, kota_asal, kota_tujuan, berat, biaya)
        if self.root is None:
            self.root = new_node
            return True
        else:
            return self._insert_recursive(self.root, new_node)

    def _insert_recursive(self, current, new_node):
        if new_node.no_resi < current.no_resi:
            if current.left is None:
                current.left = new_node
                return True
            else:
                return self._insert_recursive(current.left, new_node)
        elif new_node.no_resi > current.no_resi:
            if current.right is None:
                current.right = new_node
                return True
            else:
                return self._insert_recursive(current.right, new_node)
        else:
            return False # No. Resi duplikat / tidak unik

    def search(self, no_resi):
        return self._search_recursive(self.root, no_resi)

    def _search_recursive(self, current, no_resi):
        if current is None or current.no_resi == no_resi:
            return current
        if no_resi < current.no_resi:
            return self._search_recursive(current.left, no_resi)
        return self._search_recursive(current.right, no_resi)

    def in_order_traversal(self, current, result_list=None):
        if result_list is None:
            result_list = []
        if current:
            self.in_order_traversal(current.left, result_list)
            result_list.append(current)
            self.in_order_traversal(current.right, result_list)
        return result_list

# Inisialisasi objek BST global
resi_tree = BST()

# ==========================================
# 3. DATA STRUKTUR EXTRA CHALLENGE (MENU 3)
# ==========================================
# List untuk menyimpan data kurir
couriers = [] 
# Dictionary untuk memetakan ID Kurir -> List of No. Resi
manifest_dict = {} 

# ==========================================
# 4. ALGORITMA PENGURUTAN (SELECTION SORT)
# ==========================================
# Diwajibkan untuk NPM GENAP (Mengurutkan Biaya Terbesar -> Terkecil)
def selection_sort_descending(arr):
    n = len(arr)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if arr[j].biaya > arr[max_idx].biaya:
                max_idx = j
        arr[i], arr[max_idx] = arr[max_idx], arr[i]

# ==========================================
# 5. FUNGSI-FUNGSI IMPLEMENTASI MENU
# ==========================================

# --- MENU 1.1: Input Hub Kota Baru ---
def menu_input_hub():
    print("\n--- [1.1] Input Hub Kota Baru ---")
    nama_kota = input("Masukkan nama kota baru: ").strip()
    if not nama_kota:
        print("Nama kota tidak boleh kosong!")
        return
    
    if nama_kota in graph:
        print(f"Kota '{nama_kota}' sudah terdaftar sebagai hub!")
    else:
        graph[nama_kota] = {}
        print(f"Sukses: Kota '{nama_kota}' berhasil ditambahkan ke jaringan hub.")

# --- MENU 1.2: Input Rute Antar-Kota ---
def menu_input_rute():
    print("\n--- [1.2] Input Rute Antar-Kota ---")
    kota_a = input("Masukkan Kota Asal  : ").strip()
    kota_b = input("Masukkan Kota Tujuan: ").strip()
    
    if kota_a not in graph or kota_b not in graph:
        print("Gagal: Kedua kota harus sudah terdaftar di sistem hub!")
        return
        
    if kota_a == kota_b:
        print("Gagal: Kota asal dan tujuan tidak boleh sama!")
        return

    try:
        jarak = float(input("Masukkan jarak tempuh (KM): "))
        if jarak <= 0:
            print("Jarak harus bernilai positif!")
            return
    except ValueError:
        print("Input jarak harus berupa angka!")
        return

    # Hubungan timbal balik (Weighted Undirected)
    graph[kota_a][kota_b] = jarak
    graph[kota_b][kota_a] = jarak
    print(f"Sukses: Rute {kota_a} <=> {kota_b} sejauh {jarak} KM berhasil ditambahkan.")

# --- MENU 2.1: Input Resi Pengiriman Baru ---
def menu_input_resi():
    while True:
        print("\n--- [2.1] Input Resi Pengiriman Baru ---")
        no_resi = input("Masukkan No. Resi (4 digit, harus diawali angka 2): ").strip()
        
        # Validasi aturan NPM Genap: Panjang harus 4 digit dan diawali angka '2'
        if len(no_resi) != 4 or not no_resi.isdigit() or not no_resi.startswith('2'):
            print("Peringatan: Format No. Resi wajib 4 digit angka dan DIAWALI dengan angka '2'!")
            continue
            
        if resi_tree.search(no_resi) is not None:
            print("Gagal: No. Resi sudah terdaftar dalam sistem (Wajib Unik)!")
            continue

        nama_pengirim = input("Nama Pengirim       : ").strip()
        kota_asal = input("Kota Asal           : ").strip()
        kota_tujuan = input("Kota Tujuan         : ").strip()

        # Validasi ketersediaan rute langsung pada Graph jaringan distribusi
        if kota_asal not in graph or kota_tujuan not in graph or kota_tujuan not in graph[kota_asal]:
            print("\n>> Rute pengiriman belum tersedia dalam jaringan! <<")
            input("\nTekan Enter untuk melanjutkan...")
            break

        try:
            berat = float(input("Berat Paket (Kg)    : "))
            if berat <= 0:
                print("Berat paket harus lebih besar dari 0!")
                continue
        except ValueError:
            print("Input berat harus berupa angka!")
            continue

        # Perhitungan otomatis biaya kirim sesuai rumus
        jarak_km = graph[kota_asal][kota_tujuan]
        total_biaya = (jarak_km * 2000) + (berat * 5000)

        # Simpan ke BST
        resi_tree.insert(no_resi, nama_pengirim, kota_asal, kota_tujuan, berat, total_biaya)
        print(f"\n-> Total Biaya Kirim dihitung otomatis: Rp {total_biaya:,.0f}")
        print("Input Resi Berhasil!")
        
        pilihan = input("Apakah ingin melakukan input resi lagi (Y/N)? ").strip().upper()
        if pilihan != 'Y':
            break

# --- MENU 2.2: Lihat Seluruh Data Resi Terdaftar (In-Order Traversal) ---
def menu_lihat_resi():
    print("\n--- [2.2] Lihat Seluruh Data Resi Terdaftar (Urut No. Resi) ---")
    nodes = resi_tree.in_order_traversal(resi_tree.root)
    if not nodes:
        print("Belum ada data resi yang terdaftar di dalam sistem.")
    else:
        print(f"{'No. Resi':<10} | {'Pengirim':<15} | {'Asal':<12} | {'Tujuan':<12} | {'Berat':<8} | {'Total Biaya':<15}")
        print("-" * 80)
        for node in nodes:
            print(f"{node.no_resi:<10} | {node.nama_pengirim:<15} | {node.kota_asal:<12} | {node.kota_tujuan:<12} | {node.berat:<6} Kg | Rp {node.biaya:,.0f}")
    input("\nTekan Enter untuk kembali ke Sub Menu...")

# --- MENU 2.3: Urutkan Transaksi Resi Berdasarkan Biaya Terbesar (Selection Sort) ---
def menu_urutkan_biaya():
    print("\n--- [2.3] Urutkan Transaksi Resi Berdasarkan Biaya Terbesar ---")
    nodes = resi_tree.in_order_traversal(resi_tree.root)
    if not nodes:
        print("Belum ada data transaksi resi untuk diurutkan.")
    else:
        # Pindahkan objek dari BST ke List sementara
        temp_list = list(nodes)
        # Terapkan algoritma Selection Sort Descending
        selection_sort_descending(temp_list)
        
        print(f"{'No. Resi':<10} | {'Pengirim':<15} | {'Asal':<12} | {'Tujuan':<12} | {'Total Biaya':<15}")
        print("-" * 70)
        for node in temp_list:
            print(f"{node.no_resi:<10} | {node.nama_pengirim:<15} | {node.kota_asal:<12} | {node.kota_tujuan:<12} | Rp {node.biaya:,.0f}")
    input("\nTekan Enter untuk kembali ke Sub Menu...")

# --- MENU 3.1: Input Data Kurir (Extra Challenge) ---
def menu_input_kurir():
    while True:
        print("\n--- [3.1] Input Data Kurir ---")
        id_kurir = input("Masukkan ID Kurir  : ").strip()
        
        # Validasi ID Unik
        id_exists = any(c['id'] == id_kurir for c in couriers)
        if id_exists:
            print("Gagal: ID Kurir sudah terpakai!")
            continue
            
        nama_kurir = input("Nama Kurir         : ").strip()
        print("Jenis Kendaraan yang Tersedia: [Motor, Mobil, Truck]")
        jenis_kendaraan = input("Jenis Kendaraan    : ").strip().capitalize()
        
        if jenis_kendaraan not in ["Motor", "Mobil", "Truck"]:
            print("Gagal: Jenis kendaraan harus memilih antara Motor, Mobil, atau Truck!")
            continue

        # Simpan ke struktur list
        couriers.append({
            'id': id_kurir,
            'nama': nama_kurir,
            'kendaraan': jenis_kendaraan
        })
        # Buat alokasi manifest kosong untuk kurir tersebut di dictionary
        manifest_dict[id_kurir] = []
        
        print("\nData Kurir Berhasil Diinputkan!")
        pilihan = input("Apakah ingin menambahkan data Kurir lagi (Y/N)? ").strip().upper()
        if pilihan != 'Y':
            break

# --- MENU 3.2: Plotting Penugasan Manifest (Extra Challenge) ---
def menu_plotting_manifest():
    print("\n--- [3.2] Plotting Penugasan Manifest ---")
    if not couriers:
        print("Gagal: Daftarkan kurir terlebih dahulu di Menu 3.1!")
        return
        
    all_resi_nodes = resi_tree.in_order_traversal(resi_tree.root)
    if not all_resi_nodes:
        print("Gagal: Belum ada transaksi resi paket dalam sistem!")
        return

    # Tampilkan Seluruh Data Kurir yang ada
    print("\n=== DAFTAR KURIR AKTIF ===")
    for c in couriers:
        print(f"ID: {c['id']} | Nama: {c['nama']} | Kendaraan: {c['kendaraan']}")
        
    id_kurir = input("\nMasukkan ID Kurir yang ditugaskan: ").strip()
    # Cek validitas ID Kurir
    cur_courier = next((c for c in couriers if c['id'] == id_kurir), None)
    if not cur_courier:
        print("ID Kurir tidak ditemukan!")
        return

    while True:
        # Tampilkan Seluruh Resi Pengiriman aktif
        print("\n=== DAFTAR RESI PAKET DI SISTEM ===")
        print(f"{'No. Resi':<10} | {'Asal':<12} | {'Tujuan':<12} | {'Status Penugasan'}")
        print("-" * 55)
        for r in all_resi_nodes:
            # Pengecekan apakah resi sudah dialokasikan ke kurir mana pun
            assigned_to = None
            for k_id, resi_list in manifest_dict.items():
                if r.no_resi in resi_list:
                    assigned_to = k_id
                    break
            status_str = f"Sudah dibawa Kurir [{assigned_to}]" if assigned_to else "Belum Ditugaskan"
            print(f"{r.no_resi:<10} | {r.kota_asal:<12} | {r.kota_tujuan:<12} | {status_str}")

        no_resi_input = input("\nMasukkan No. Resi barang yang diserahkan ke kurir: ").strip()
        
        # Cari data resi di BST
        target_resi = resi_tree.search(no_resi_input)
        if not target_resi:
            print("Feedback: No. Resi tidak valid atau tidak ditemukan!")
            continue

        # Cek validasi: 1 paket resi hanya boleh dibawa 1 kurir
        already_assigned = False
        for k_id, resi_list in manifest_dict.items():
            if no_resi_input in resi_list:
                already_assigned = True
                break
                
        if already_assigned:
            print("Feedback Gagal: Paket ini sudah berada di dalam manifest kurir lain!")
        else:
            manifest_dict[id_kurir].append(no_resi_input)
            print(f"Feedback Sukses: Resi {no_resi_input} dimasukkan ke manifest Kurir {cur_courier['nama']}.")

        pilihan = input("\nApakah ingin menambah paket resi lagi ke kurir ini (Y/N)? ").strip().upper()
        if pilihan != 'Y':
            break

# --- MENU 3.3: Tampil Manifest & Aturan Bonus Insentif (Extra Challenge) ---
def menu_tampil_manifest():
    print("\n--- [3.3] Tampil Manifest & Aturan Bonus Insentif ---")
    if not couriers:
        print("Belum ada data kurir di dalam sistem.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    for c in couriers:
        k_id = c['id']
        resi_list = manifest_dict.get(k_id, [])
        jumlah_paket = len(resi_list)

        # Penentuan Lencana & Komisi berdasarkan jumlah paket otomatis (berjenjang)
        if jumlah_paket == 0:
            lencana = "Kurir Santai"
            bonus = 0
        elif 1 <= jumlah_paket <= 3:
            lencana = "Kurir Reguler"
            bonus = 25000
        elif 4 <= jumlah_paket <= 6:
            lencana = "Kurir Produktif"
            bonus = 60000
        else: # > 6 paket
            lencana = "Kurir Elite"
            bonus = 120000

        print("=" * 60)
        print(f"KURIR      : {c['nama']} (ID: {k_id})")
        print(f"Kendaraan  : {c['kendaraan']}")
        print(f"Lencana    : {lencana}")
        print(f"Komisi     : Rp {bonus:,.0f}")
        print("-" * 60)
        print("Daftar Paket yang Dibawa:")
        
        if jumlah_paket == 0:
            print("  (Tidak membawa paket/Manifest Kosong)")
        else:
            print(f"  {'No. Resi':<10} | {'Pengirim':<15} | {'Tujuan':<15}")
            for nr in resi_list:
                node = resi_tree.search(nr)
                if node:
                    print(f"  {node.no_resi:<10} | {node.nama_pengirim:<15} | {node.kota_tujuan:<15}")
        print("=" * 60 + "\n")

    input("Tekan Enter untuk kembali ke Sub Menu...")

# ==========================================
# 6. MANAGER STRUKTUR MENU CLI
# ==========================================
def main_menu():
    while True:
        print("\n=============================================")
        print("        SISTEM INFORMASI LOGISTIK (SILOG)    ")
        print("=============================================")
        print("1) Kelola Jaringan Hub dan Rute Logistik")
        print("2) Kelola Administrasi Resi Pengiriman")
        print("3) Kelola Kurir dan Manifest Pengantaran (EC)")
        print("0) Exit Program")
        print("=============================================")
        
        pilihan = input("Pilih Menu Utama (0-3): ").strip()
        
        if pilihan == '1':
            while True:
                print("\n>> SUB MENU: KELOLA JARINGAN HUB <<")
                print("1.1) Input Hub Kota Baru")
                print("1.2) Input Rute Antar-Kota")
                print("9)   Kembali ke MENU UTAMA")
                sub_pil = input("Pilih Sub Menu: ").strip()
                if sub_pil == '1.1':
                    menu_input_hub()
                elif sub_pil == '1.2':
                    menu_input_rute()
                elif sub_pil == '9':
                    break
                else:
                    print("Pilihan sub menu tidak valid.")
                    
        elif pilihan == '2':
            while True:
                print("\n>> SUB MENU: KELOLA ADMINISTRASI RESI <<")
                print("2.1) Input Resi Pengiriman Baru")
                print("2.2) Lihat Seluruh Data Resi Terdaftar")
                print("2.3) Urutkan Transaksi Resi Berdasarkan Biaya Terbesar")
                print("9)   Kembali ke MENU UTAMA")
                sub_pil = input("Pilih Sub Menu: ").strip()
                if sub_pil == '2.1':
                    menu_input_resi()
                elif sub_pil == '2.2':
                    menu_lihat_resi()
                elif sub_pil == '2.3':
                    menu_urutkan_biaya()
                elif sub_pil == '9':
                    break
                else:
                    print("Pilihan sub menu tidak valid.")

        elif pilihan == '3':
            while True:
                print("\n>> SUB MENU: KELOLA KURIR & MANIFEST <<")
                print("3.1) Input Data Kurir")
                print("3.2) Plotting Penugasan Manifest")
                print("3.3) Tampil Manifest & Aturan Bonus Insentif")
                print("9)   Kembali ke MENU UTAMA")
                sub_pil = input("Pilih Sub Menu: ").strip()
                if sub_pil == '3.1':
                    menu_input_kurir()
                elif sub_pil == '3.2':
                    menu_plotting_manifest()
                elif sub_pil == '3.3':
                    menu_tampil_manifest()
                elif sub_pil == '9':
                    break
                else:
                    print("Pilihan sub menu tidak valid.")
                    
        elif pilihan == '0':
            print("\nSistem dimatikan. Terima kasih telah menggunakan SILOG!")
            break
        else:
            print("Pilihan Menu Utama tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main_menu()