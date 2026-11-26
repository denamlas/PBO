"""
tenaga_medis.py
SUPERCLASS: TenagaMedis
Menyimpan atribut dan perilaku umum yang dimiliki semua tenaga medis di klinik.
"""


class TenagaMedis:
    # Constructor berparameter: dipanggil saat objek dibuat
    def __init__(self, id_staf, nama, umur, aktif=True):
        # Atribut PRIVATE (diawali __) -> tidak bisa diakses langsung dari luar class
        self.__id_staf = id_staf
        self.__nama = nama
        self.__umur = umur
        self.__aktif = aktif

    # ---------- GETTER (akses baca atribut private) ----------
    def get_id_staf(self):
        return self.__id_staf

    def get_nama(self):
        return self.__nama

    def get_umur(self):
        return self.__umur

    def is_aktif(self):
        return self.__aktif

    # ---------- SETTER / method khusus untuk mengubah data ----------
    def set_nama(self, nama_baru):
        # Validasi supaya data tetap konsisten (bagian dari enkapsulasi)
        if nama_baru.strip():
            self.__nama = nama_baru.strip()

    def set_umur(self, umur_baru):
        if umur_baru > 0:
            self.__umur = umur_baru

    # ---------- METHOD TAMBAHAN ----------
    def ubah_status(self, aktif):
        """Mengubah status tugas tenaga medis (aktif / cuti)."""
        self.__aktif = aktif

    def cek_status(self):
        """Mengembalikan status tugas dalam bentuk teks."""
        return "Aktif bertugas" if self.__aktif else "Tidak aktif / Cuti"

    def get_peran(self):
        """Peran umum; akan di-override (polymorphism) oleh subclass."""
        return "Tenaga Medis"

    def info(self):
        """Menampilkan informasi umum tenaga medis."""
        return (f"[{self.get_peran()}] ID: {self.__id_staf} | Nama: {self.__nama} | "
                f"Umur: {self.__umur} | Status: {self.cek_status()}")
