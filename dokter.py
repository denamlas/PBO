"""
dokter.py
SUBCLASS 1: Dokter (extends TenagaMedis)
Dokter memeriksa beberapa Pasien -> relasi dengan class Pasien.
"""
from tenaga_medis import TenagaMedis


class Dokter(TenagaMedis):
    def __init__(self, id_staf, nama, umur, spesialisasi, tarif, aktif=True):
        # Memanggil constructor superclass untuk mengisi atribut bawaan
        super().__init__(id_staf, nama, umur, aktif)
        # Atribut private milik Dokter
        self.__spesialisasi = spesialisasi
        self.__tarif = tarif
        # Daftar pasien yang diperiksa (relasi: 1 Dokter -> banyak Pasien)
        self.__daftar_pasien = []

    # ---------- GETTER ----------
    def get_spesialisasi(self):
        return self.__spesialisasi

    def get_tarif(self):
        return self.__tarif

    def get_daftar_pasien(self):
        # Mengembalikan salinan list agar list asli tidak diubah dari luar
        return list(self.__daftar_pasien)

    # ---------- SETTER ----------
    def set_spesialisasi(self, spesialisasi):
        if spesialisasi.strip():
            self.__spesialisasi = spesialisasi.strip()

    def set_tarif(self, tarif):
        if tarif >= 0:
            self.__tarif = tarif

    # ---------- METHOD TAMBAHAN ----------
    def periksa_pasien(self, pasien):
        """Dokter memeriksa pasien: pasien masuk ke daftar & statusnya diperbarui."""
        if pasien in self.__daftar_pasien:
            return False  # sudah pernah diperiksa dokter ini
        self.__daftar_pasien.append(pasien)
        pasien.tandai_diperiksa(self)  # menghubungkan Pasien ke Dokter
        return True

    def hitung_pendapatan(self):
        """Total pendapatan = tarif x jumlah pasien yang diperiksa."""
        return self.__tarif * len(self.__daftar_pasien)

    # ---------- OVERRIDE (polymorphism) ----------
    def get_peran(self):
        return "Dokter"

    def info(self):
        return (super().info() + f" | Spesialis: {self.__spesialisasi} | "
                f"Tarif: Rp{self.__tarif:,} | Pasien diperiksa: {len(self.__daftar_pasien)}")
