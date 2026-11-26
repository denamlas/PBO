"""
perawat.py
SUBCLASS 2: Perawat (extends TenagaMedis)
"""
from tenaga_medis import TenagaMedis


class Perawat(TenagaMedis):
    def __init__(self, id_staf, nama, umur, shift, bagian, aktif=True):
        super().__init__(id_staf, nama, umur, aktif)
        # Atribut private milik Perawat
        self.__shift = shift      # Pagi / Siang / Malam
        self.__bagian = bagian    # contoh: IGD, Rawat Inap, Poli Umum
        self.__jumlah_tugas = 0   # jumlah tugas yang sudah dikerjakan

    # ---------- GETTER ----------
    def get_shift(self):
        return self.__shift

    def get_bagian(self):
        return self.__bagian

    def get_jumlah_tugas(self):
        return self.__jumlah_tugas

    # ---------- SETTER ----------
    def set_shift(self, shift):
        if shift.strip():
            self.__shift = shift.strip()

    def set_bagian(self, bagian):
        if bagian.strip():
            self.__bagian = bagian.strip()

    # ---------- METHOD TAMBAHAN ----------
    def catat_tugas(self):
        """Mencatat satu tugas (misal: cek tensi pasien) yang selesai dikerjakan."""
        self.__jumlah_tugas += 1

    def ganti_shift(self, shift_baru):
        """Memindahkan perawat ke shift lain."""
        self.set_shift(shift_baru)

    # ---------- OVERRIDE (polymorphism) ----------
    def get_peran(self):
        return "Perawat"

    def info(self):
        return (super().info() + f" | Shift: {self.__shift} | Bagian: {self.__bagian} | "
                f"Tugas selesai: {self.__jumlah_tugas}")
