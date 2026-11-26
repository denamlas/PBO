"""
main.py
MAIN FILE - Aplikasi Klinik Sederhana (CLI)
Menjalankan menu teks untuk mengelola Dokter, Perawat, dan Pasien.
"""
from dokter import Dokter
from perawat import Perawat
from pasien import Pasien

# Penyimpanan data sementara (in-memory) berupa list objek
daftar_tenaga = []   # berisi objek Dokter dan Perawat (polymorphism)
daftar_pasien = []   # berisi objek Pasien


# ===================== FUNGSI BANTU =====================
def input_angka(pesan):
    """Meminta input angka; mengulang sampai pengguna memasukkan angka valid."""
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("  ! Masukkan angka yang valid.")


def cari_tenaga_by_id(id_staf):
    for t in daftar_tenaga:
        if t.get_id_staf().lower() == id_staf.lower():
            return t
    return None


def cari_pasien_by_id(id_pasien):
    for p in daftar_pasien:
        if p.get_id_pasien().lower() == id_pasien.lower():
            return p
    return None


def data_awal():
    """Mengisi beberapa data contoh agar aplikasi langsung bisa dicoba."""
    daftar_tenaga.append(Dokter("D01", "dr. Budi Santoso", 40, "Umum", 100000))
    daftar_tenaga.append(Dokter("D02", "dr. Sari Lestari", 35, "Anak", 150000))
    daftar_tenaga.append(Perawat("P01", "Ani Wijaya", 28, "Pagi", "Poli Umum"))
    daftar_pasien.append(Pasien("PS01", "Rudi", 30, "Demam"))
    daftar_pasien.append(Pasien("PS02", "Dina", 8, "Batuk pilek"))


# ===================== 1. TAMBAH DATA =====================
def tambah_data():
    print("\n--- TAMBAH DATA ---\n1. Dokter\n2. Perawat\n3. Pasien")
    pilih = input("Pilih: ")
    if pilih in ("1", "2"):
        id_staf = input("ID Staf      : ").strip()
        if cari_tenaga_by_id(id_staf):
            print("  ! ID sudah digunakan.")
            return
        nama = input("Nama         : ").strip()
        umur = input_angka("Umur         : ")
        if pilih == "1":
            spes = input("Spesialisasi : ").strip()
            tarif = input_angka("Tarif periksa: ")
            daftar_tenaga.append(Dokter(id_staf, nama, umur, spes, tarif))  # buat objek Dokter
        else:
            shift = input("Shift (Pagi/Siang/Malam): ").strip()
            bagian = input("Bagian       : ").strip()
            daftar_tenaga.append(Perawat(id_staf, nama, umur, shift, bagian))  # buat objek Perawat
        print("  Data tenaga medis berhasil ditambahkan.")
    elif pilih == "3":
        id_p = input("ID Pasien : ").strip()
        if cari_pasien_by_id(id_p):
            print("  ! ID sudah digunakan.")
            return
        nama = input("Nama      : ").strip()
        umur = input_angka("Umur      : ")
        keluhan = input("Keluhan   : ").strip()
        daftar_pasien.append(Pasien(id_p, nama, umur, keluhan))  # buat objek Pasien
        print("  Data pasien berhasil ditambahkan.")
    else:
        print("  ! Pilihan tidak valid.")


# ===================== 2. TAMPILKAN DATA =====================
def tampilkan_data():
    print("\n--- TAMPILKAN DATA ---\n1. Semua tenaga medis\n2. Semua pasien\n3. Pasien per dokter")
    pilih = input("Pilih: ")
    if pilih == "1":
        if not daftar_tenaga:
            print("  (Belum ada data)")
        for t in daftar_tenaga:
            print(" ", t.info())   # polymorphism: info() sesuai jenis objek
    elif pilih == "2":
        if not daftar_pasien:
            print("  (Belum ada data)")
        for p in daftar_pasien:
            print(" ", p.info())
    elif pilih == "3":
        ada = False
        for t in daftar_tenaga:
            if isinstance(t, Dokter):
                ada = True
                print(f"  {t.get_nama()} (pendapatan: Rp{t.hitung_pendapatan():,})")
                pasien_dokter = t.get_daftar_pasien()
                if not pasien_dokter:
                    print("     - belum memeriksa pasien")
                for p in pasien_dokter:
                    print(f"     - {p.get_nama()} ({p.get_keluhan()})")
        if not ada:
            print("  (Belum ada dokter)")
    else:
        print("  ! Pilihan tidak valid.")


# ===================== 3. CARI DATA =====================
def cari_data():
    print("\n--- CARI DATA ---\n1. Tenaga medis (nama)\n2. Pasien (nama)")
    pilih = input("Pilih: ")
    kata = input("Kata kunci nama: ").strip().lower()
    if pilih == "1":
        hasil = [t for t in daftar_tenaga if kata in t.get_nama().lower()]
    elif pilih == "2":
        hasil = [p for p in daftar_pasien if kata in p.get_nama().lower()]
    else:
        print("  ! Pilihan tidak valid.")
        return
    if hasil:
        for h in hasil:
            print(" ", h.info())
    else:
        print("  Data tidak ditemukan.")


# ===================== 4. UBAH DATA =====================
def ubah_data():
    print("\n--- UBAH DATA ---\n1. Tenaga medis\n2. Pasien")
    pilih = input("Pilih: ")
    if pilih == "1":
        t = cari_tenaga_by_id(input("ID Staf: ").strip())
        if not t:
            print("  Data tidak ditemukan.")
            return
        print(" ", t.info())
        nama = input("Nama baru (kosong = tetap): ")
        if nama:
            t.set_nama(nama)
        umur = input("Umur baru (kosong = tetap): ")
        if umur.isdigit():
            t.set_umur(int(umur))
        # Ubah atribut khusus sesuai jenis objek
        if isinstance(t, Dokter):
            spes = input("Spesialisasi baru (kosong = tetap): ")
            if spes:
                t.set_spesialisasi(spes)
            tarif = input("Tarif baru (kosong = tetap): ")
            if tarif.isdigit():
                t.set_tarif(int(tarif))
        elif isinstance(t, Perawat):
            shift = input("Shift baru (kosong = tetap): ")
            if shift:
                t.ganti_shift(shift)
            bagian = input("Bagian baru (kosong = tetap): ")
            if bagian:
                t.set_bagian(bagian)
        print("  Data berhasil diubah.")
    elif pilih == "2":
        p = cari_pasien_by_id(input("ID Pasien: ").strip())
        if not p:
            print("  Data tidak ditemukan.")
            return
        print(" ", p.info())
        nama = input("Nama baru (kosong = tetap): ")
        if nama:
            p.set_nama(nama)
        umur = input("Umur baru (kosong = tetap): ")
        if umur.isdigit():
            p.set_umur(int(umur))
        keluhan = input("Keluhan baru (kosong = tetap): ")
        if keluhan:
            p.set_keluhan(keluhan)
        print("  Data berhasil diubah.")
    else:
        print("  ! Pilihan tidak valid.")


# ===================== 5. CEK STATUS DATA =====================
def cek_status():
    print("\n--- CEK STATUS DATA ---\n1. Status tenaga medis\n2. Status pasien\n3. Ubah status tenaga medis (aktif/cuti)")
    pilih = input("Pilih: ")
    if pilih == "1":
        t = cari_tenaga_by_id(input("ID Staf: ").strip())
        print(f"  {t.get_nama()} -> {t.cek_status()}" if t else "  Data tidak ditemukan.")
    elif pilih == "2":
        p = cari_pasien_by_id(input("ID Pasien: ").strip())
        print(f"  {p.get_nama()} -> {p.get_status()}" if p else "  Data tidak ditemukan.")
    elif pilih == "3":
        t = cari_tenaga_by_id(input("ID Staf: ").strip())
        if not t:
            print("  Data tidak ditemukan.")
            return
        t.ubah_status(not t.is_aktif())   # toggle status
        print(f"  Status {t.get_nama()} sekarang: {t.cek_status()}")
    else:
        print("  ! Pilihan tidak valid.")


# ===================== 6. PERIKSA PASIEN (RELASI) =====================
def periksa_pasien():
    print("\n--- PERIKSA PASIEN ---")
    d = cari_tenaga_by_id(input("ID Dokter: ").strip())
    if not isinstance(d, Dokter):
        print("  Dokter tidak ditemukan.")
        return
    if not d.is_aktif():
        print("  Dokter sedang tidak aktif.")
        return
    p = cari_pasien_by_id(input("ID Pasien: ").strip())
    if not p:
        print("  Pasien tidak ditemukan.")
        return
    if d.periksa_pasien(p):   # relasi: Dokter memeriksa Pasien
        print(f"  {d.get_nama()} memeriksa {p.get_nama()}.")
    else:
        print("  Pasien sudah pernah diperiksa dokter ini.")


# ===================== MENU UTAMA =====================
def main():
    data_awal()
    while True:
        print("\n===== APLIKASI KLINIK SEDERHANA =====")
        print("1. Tambah data")
        print("2. Tampilkan data")
        print("3. Cari data")
        print("4. Ubah data")
        print("5. Cek status data")
        print("6. Periksa pasien")
        print("0. Keluar")
        pilih = input("Pilih menu: ").strip()
        if pilih == "1":
            tambah_data()
        elif pilih == "2":
            tampilkan_data()
        elif pilih == "3":
            cari_data()
        elif pilih == "4":
            ubah_data()
        elif pilih == "5":
            cek_status()
        elif pilih == "6":
            periksa_pasien()
        elif pilih == "0":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("  ! Menu tidak valid.")


# Titik masuk program
if __name__ == "__main__":
    main()
