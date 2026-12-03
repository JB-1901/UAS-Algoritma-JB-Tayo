from datetime import datetime

def input_tanggal():
    """Meminta input tanggal dari user atau menggunakan tanggal hari ini secara otomatis."""
    tanggal_hari_ini = datetime.now().strftime("%d-%m-%Y %H:%M")
    tgl = input(f"Masukkan tanggal (DD-MM-YYYY) [Tekan Enter untuk hari ini: {tanggal_hari_ini}]: ").strip()
    return tgl if tgl else tanggal_hari_ini

def main():
    # Inisialisasi variabel saldo & total pemasukan/pengeluaran
    saldo_pribadi = 0
    saldo_organisasi = 0
    pemasukan_pribadi = 0
    pemasukan_organisasi = 0
    pengeluaran_organisasi = 0
    total_primer = 0
    total_sekunder = 0
    total_tersier = 0

    riwayat_transaksi = []

    while True:
        print("\n=== MENU UTAMA DUAL-WALLET ===")
        print("1. Dompet Pribadi")
        print("2. Dompet Organisasi")
        print("3. Lihat Ringkasan")
        print("4. Keluar")

        pilihan_menu = input("Pilih menu (1-4): ").strip()

        if pilihan_menu == "4":
            print("Terima kasih! Program selesai.")
            break

        # OPSI 3: RINGKASAN LENGKAP
        elif pilihan_menu == "3":
            waktu_cetak = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            total_pengeluaran_pribadi = total_primer + total_sekunder + total_tersier

            print("\n============================================================")
            print("                 RINGKASAN KEUANGAN LENGKAP")
            print(f"                 Dicetak pada: {waktu_cetak}")
            print("============================================================")
            
            print("\n[1] DOMPET PRIBADI")
            print(f"  - Total Pemasukan   : Rp {pemasukan_pribadi:,.0f}")
            print(f"  - Total Pengeluaran : Rp {total_pengeluaran_pribadi:,.0f}")
            print(f"  - Saldo Saat Ini    : Rp {saldo_pribadi:,.0f}")
            print("  - Rincian Pengeluaran:")
            print(f"      * Primer        : Rp {total_primer:,.0f}")
            print(f"      * Sekunder      : Rp {total_sekunder:,.0f}")
            print(f"      * Tersier       : Rp {total_tersier:,.0f}")

            print("\n[2] DOMPET ORGANISASI")
            print(f"  - Total Pemasukan   : Rp {pemasukan_organisasi:,.0f}")
            print(f"  - Total Pengeluaran : Rp {pengeluaran_organisasi:,.0f}")
            print(f"  - Saldo Saat Ini    : Rp {saldo_organisasi:,.0f}")

            print("\n[3] RIWAYAT TRANSAKSI LENGKAP")
            if not riwayat_transaksi:
                print("  Belum ada transaksi yang tercatat.")
            else:
                for i, trx in enumerate(riwayat_transaksi, start=1):
                    print(f"  {i}. [{trx['tanggal']}] {trx['dompet']} | {trx['jenis']} ({trx['kategori']})")
                    print(f"     Nominal: Rp {trx['nominal']:,.0f} | Keterangan: {trx['keterangan']}")
            print("============================================================")
            continue

        # OPSI 1 & 2: INPUT PEMASUKAN & PENGELUARAN
        elif pilihan_menu in ("1", "2"):
            nama_dompet = "Dompet Pribadi" if pilihan_menu == "1" else "Dompet Organisasi"
            print(f"\n--- TRANSAKSI {nama_dompet.upper()} ---")
            print("1. Pemasukan")
            print("2. Pengeluaran")
            jenis_transaksi = input("Pilih jenis transaksi (1-2): ").strip()

            if jenis_transaksi not in ("1", "2"):
                print("Jenis transaksi tidak valid.")
                continue

            try:
                nominal = float(input("Masukkan nominal (Rp): "))
            except ValueError:
                print("Input tidak valid! Nominal harus berupa angka.")
                continue

            if nominal <= 0:
                print("Nominal harus lebih dari 0.")
                continue

            tanggal_trx = input_tanggal()
            keterangan = input("Masukkan keterangan / sumber dana (contoh: Gaji, Makan, Kas): ").strip()
            if not keterangan:
                keterangan = "-"

            # PROSES PEMASUKAN
            if jenis_transaksi == "1":
                if pilihan_menu == "1":
                    saldo_pribadi += nominal
                    pemasukan_pribadi += nominal
                    saldo_terbaru = saldo_pribadi
                else:
                    saldo_organisasi += nominal
                    pemasukan_organisasi += nominal
                    saldo_terbaru = saldo_organisasi

                riwayat_transaksi.append({
                    "tanggal": tanggal_trx,
                    "dompet": nama_dompet,
                    "jenis": "Pemasukan",
                    "kategori": "Dana Masuk",
                    "keterangan": keterangan,
                    "nominal": nominal
                })

                print("\n--- BUKTI PEMASUKAN BERHASIL DICATAT ---")
                print(f"  Dompet     : {nama_dompet}")
                print(f"  Tanggal    : {tanggal_trx}")
                print(f"  Keterangan : {keterangan}")
                print(f"  Nominal    : +Rp {nominal:,.0f}")
                print(f"  Saldo Kini : Rp {saldo_terbaru:,.0f}")
                print("-----------------------------------------")

            # PROSES PENGELUARAN
            elif jenis_transaksi == "2":
                if pilihan_menu == "1":
                    if nominal > saldo_pribadi:
                        print("Gagal: Saldo pribadi tidak mencukupi.")
                        continue

                    batal_transaksi = False
                    while True:
                        print("\nKategori Pengeluaran Pribadi:")
                        print("1. Primer   (Kebutuhan pokok: makan, transportasi, tagihan)")
                        print("2. Sekunder (Kebutuhan penunjang: hiburan, nongkrong, aksesoris)")
                        print("3. Tersier  (Keinginan/mewah: hobi mahal, barang branded)")
                        kategori = input("Pilih kategori (1-3): ").strip()

                        if kategori == "1":
                            # Primer: Langsung diproses tanpa peringatan
                            total_primer += nominal
                            nama_kategori = "Primer"
                            break

                        elif kategori == "2":
                            print("\n[!] PERINGATAN & PENGINGAT (SEKUNDER)")
                            print("    Pengeluaran ini bersifat sekunder (penunjang, bukan kebutuhan pokok).")
                            print("    Coba pikirkan kembali: Apakah pengeluaran ini benar-benar sepadan (worth it)?")
                            konfirmasi = input("    Tetap lanjutkan transaksi ini? (y/n): ").strip().lower()
                            if konfirmasi == "y":
                                total_sekunder += nominal
                                nama_kategori = "Sekunder"
                                break
                            else:
                                print("Transaksi dibatalkan. Bagus, Anda berhasil menahan pengeluaran sekunder!")
                                batal_transaksi = True
                                break

                        elif kategori == "3":
                            print("\n[!!] PERINGATAN KERAS & PENGINGAT (TERSIER)")
                            print("     Pengeluaran ini termasuk kategori tersier (keinginan / gaya hidup).")
                            print("     Ingat tujuan keuangan Anda: Apakah barang/hal ini benar-benar worth it?")
                            konfirmasi = input("     Yakin ingin tetap mengeluarkan dana ini? (y/n): ").strip().lower()
                            if konfirmasi == "y":
                                total_tersier += nominal
                                nama_kategori = "Tersier"
                                break
                            else:
                                print("Transaksi dibatalkan. Keputusan bijak untuk menghemat dana Anda!")
                                batal_transaksi = True
                                break

                        else:
                            print("Kategori tidak valid, silakan pilih 1, 2, atau 3.")

                    if batal_transaksi:
                        continue

                    saldo_pribadi -= nominal
                    saldo_terbaru = saldo_pribadi

                else:
                    if nominal > saldo_organisasi:
                        print("Gagal: Saldo organisasi tidak mencukupi.")
                        continue
                    saldo_organisasi -= nominal
                    pengeluaran_organisasi += nominal
                    nama_kategori = "Operasional Organisasi"
                    saldo_terbaru = saldo_organisasi

                riwayat_transaksi.append({
                    "tanggal": tanggal_trx,
                    "dompet": nama_dompet,
                    "jenis": "Pengeluaran",
                    "kategori": nama_kategori,
                    "keterangan": keterangan,
                    "nominal": nominal
                })

                print("\n--- BUKTI PENGELUARAN BERHASIL DICATAT ---")
                print(f"  Dompet     : {nama_dompet}")
                print(f"  Tanggal    : {tanggal_trx}")
                print(f"  Kategori   : {nama_kategori}")
                print(f"  Keterangan : {keterangan}")
                print(f"  Nominal    : -Rp {nominal:,.0f}")
                print(f"  Saldo Kini : Rp {saldo_terbaru:,.0f}")
                print("-------------------------------------------")

        else:
            print("Pilihan menu tidak valid.")


if __name__ == "__main__":
    main()
