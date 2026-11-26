"""
pasien.py
CLASS RELASI (ASSOCIATION): Pasien
Satu Dokter memeriksa beberapa Pasien. Pasien menyimpan referensi ke Dokter
yang memeriksanya (setelah diperiksa).
"""


class Pasien:
    def __init__(self, id_pasien, nama, umur, keluhan):
        # Atribut private
        self.__id_pasien = id_pasien
        self.__nama = nama
        self.__umur = umur
        self.__keluhan = keluhan
        self.__status = "Menunggu"   # Menunggu / Sudah Diperiksa
        self.__dokter = None         # relasi ke objek Dokter

    # ---------- GETTER ----------
    def get_id_pasien(self):
        return self.__id_pasien

    def get_nama(self):
        return self.__nama

    def get_umur(self):
        return self.__umur

    def get_keluhan(self):
        return self.__keluhan

    def get_status(self):
        return self.__status

    def get_dokter(self):
        return self.__dokter

    # ---------- SETTER ----------
    def set_nama(self, nama):
        if nama.strip():
            self.__nama = nama.strip()

    def set_umur(self, umur):
        if umur > 0:
            self.__umur = umur

    def set_keluhan(self, keluhan):
        if keluhan.strip():
            self.__keluhan = keluhan.strip()

    # ---------- METHOD TAMBAHAN ----------
    def tandai_diperiksa(self, dokter):
        """Dipanggil oleh Dokter saat pemeriksaan: simpan dokter & ubah status."""
        self.__dokter = dokter
        self.__status = "Sudah Diperiksa"

    def info(self):
        nama_dokter = self.__dokter.get_nama() if self.__dokter else "-"
        return (f"[Pasien] ID: {self.__id_pasien} | Nama: {self.__nama} | Umur: {self.__umur} | "
                f"Keluhan: {self.__keluhan} | Status: {self.__status} | Dokter: {nama_dokter}")
