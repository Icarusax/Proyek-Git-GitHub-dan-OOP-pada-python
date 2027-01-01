class Barang:
    def __init__(self, nama: str, harga: float, stok: int):
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def _repr_(self) -> str:
        return f"Barang: {self.nama}, harga: {self.harga}, stok: {self.stok}"

class Keranjang:
    def __init__(self):
        self.items: dict[str, dict] = {}

    def tambah(self, barang: Barang, jumlah: int = 1) -> None:
        if jumlah <= 0:
            raise ValueError("Jumlah barang yang ditambahkan harus > 0.")
        elif jumlah > barang.stok:
            raise ValueError(f"Stok {barang.nama} tidak cukup (tersisa {barang.stok}).")
        elif barang.nama in self.items:
            self.items[barang.nama]["jumlah"] += jumlah
        else:
            self.items[barang.nama] = {"barang": barang, "jumlah": jumlah}
        barang.stok -= jumlah

    def hapus(self, nama_barang: str) -> None:
        if nama_barang not in self.items:
            raise ValueError(f"Barang {nama_barang} tidak ditemukan di keranjang.")
        entri = self.items.pop(nama_barang)
        entri["barang"].stok += entri["jumlah"]

    def vektor_harga_jumlah(self) -> tuple[list[float], list[int]]:
        vektor_harga = [entri["barang"].harga for entri in self.items.values()]
        vektor_jumlah = [entri["jumlah"] for entri in self.items.values()]
        return vektor_harga, vektor_jumlah

    def total(self) -> float:
        vektor_harga, vektor_jumlah = self.vektor_jumlah()
        return sum(harga * jumlah for harga, jumlah in zip(vektor_harga, vektor_jumlah))