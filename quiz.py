import multiprocessing
import os
import time

def proses_transaksi(harga_dasar):
    """
    Fungsi ini menjalankan logika yang sama untuk setiap data:
    1. Potong Diskon 15%
    2. Tambah Pajak (PPN) 11%
    """
    nama_proses = multiprocessing.current_process().name
    process_id = os.getpid()
    
    print(f"[{nama_proses} - PID {process_id}] Memproses transaksi: Rp{harga_dasar:,}")
    
    diskon = harga_dasar * 0.15
    setelah_diskon = harga_dasar - diskon
    pajak = setelah_diskon * 0.11
    total_akhir = setelah_diskon + pajak
    
    time.sleep(0.5) 
    
    return round(total_akhir, 2)

if __name__ == "__main__":
    daftar_belanja = [150000, 200000, 500000, 75000, 1250000, 320000, 45000, 850000, 120000, 600000]
    
    print("=== SISTEM KASIR DIGITAL PARALEL (DATA PARALLELISM) ===")
    print(f"Total Transaksi Masuk: {len(daftar_belanja)}\n")
    
    start_time = time.time()

    with multiprocessing.Pool(processes=4) as pool:
        hasil_transaksi = pool.map(proses_transaksi, daftar_belanja)

    end_time = time.time()

    print("\n" + "="*50)
    print(f"HASIL AKHIR (Total setelah Pajak & Diskon):")
    print(hasil_transaksi)
    print(f"\nWaktu Eksekusi Total: {end_time - start_time:.4f} detik")
    print("="*50)