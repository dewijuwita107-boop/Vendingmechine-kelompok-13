# Program : Simulasi Vending Machine Minuman (QRIS, mode super-loop)
# Kelompok : 13
# Mata Kuliah : Berpikir Komputasional
# Data minuman disimpan di luar loop agar stoknya 'persistent' (tidak ke-reset)

DATA_MINUMAN = [
    ["A1", "Coca Cola", 8000, 8],
    ["A2", "Teh Botol Sosro", 7000, 8],
    ["A3", "Aqua", 5000, 8],
    ["A4", "Pocari Sweat", 9000, 8],
    ["A5", "Susu UHT", 8000, 8],
    ["A6", "Kopi Nescafe", 12000, 8]
]

while True:
    
    print("\n=== SELAMAT DATANG DI VENDING MACHINE MINUMAN K53 ===")
    print("=== Sistem Pembayaran Menggunakan QRIS ===")
    
    print("\nDaftar Minuman Tersedia:")
    print("--------------------------------------------")
    print("Kode | Nama Minuman      | Harga   | Stok")
    print("--------------------------------------------")
    for item in DATA_MINUMAN:
        print(f"{item[0]}   | {item[1]:18} | Rp{item[2]} | {item[3]}")

    kode = input("\nMasukkan kode minuman (atau ketik 'X' untuk selesai): ").upper()

    if kode == 'X':
        break

    # Pencarian produk berdasarkan kode
    produk_ditemukan = False
    
    for item in DATA_MINUMAN:
        if kode == item[0]: 
            produk_ditemukan = True

            if item[3] == 0:
                print("❌ Stok habis, silakan pilih minuman lain.")
                break

            print(f"Anda memilih {item[1]} seharga Rp{item[2]}")
            konfirmasi = input("Lanjutkan pembayaran? (y/n): ").lower()

            if konfirmasi == 'y':
                print(f"Harga {item[1]} adalah Rp{item[2]}")
                bayar = int(input("Masukkan nominal pembayaran (simulasi QRIS): Rp "))

                if bayar == item[2]:
                    item[3] -= 1  
                    print(f"✅ Pembayaran berhasil! Silakan ambil {item[1]}.")
                    print(f"Sisa stok {item[1]} sekarang: {item[3]}")
                else:
                    print("❌ Pembayaran gagal, transaksi dibatalkan.")
                
                break # 'while' loop akan mengulang
            
            else:
                # Jika pengguna input 'n' (batal konfirmasi)
                print("Pemilihan dibatalkan. Silakan pilih produk lain.")
                break # Keluar 'for' loop, 'while' loop akan mengulang

    # Poin 7: Kode tidak valid
    if not produk_ditemukan:
        print("❌ Kode tidak valid. Silakan coba lagi.")
        
print("\n=== Transaksi Selesai ===")
print("Terima kasih telah menggunakan Vending Machine K53!")