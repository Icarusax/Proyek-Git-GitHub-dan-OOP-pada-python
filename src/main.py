from kasir import Barang, Keranjang
from dompet import DompetDigital
from tarif import TarifMotor, TarifMobil, TarifBus

def jalankan_simulasi():
    print("~~~SIMULASI FIN-OOP-TRACKER~~~")
    dompet = DompetDigital("Rusdi", saldo_awal=250000)
    dompet.setor(50000)

    keranjang = Keranjang()
    baby_oil = Barang("Baby oil 100 ml", 16000, stok=20)
    roma_kelapa = Barang("Biskuit roma kelapa", 11000, stok=6)
    keranjang.tambah(baby_oil, 2)
    keranjang.tambah(roma_kelapa, 1)

    total_belanja = keranjang.total()
    dompet.tarik(total_belanja)
    print(f"Total belanja: Rp.{total_belanja}")
    print(f"Sisa saldo: Rp.{dompet.saldo}")
    print(f"Total dompet: {DompetDigital.jumlah_dompet} akun")

    moda_list = [TarifMotor(), TarifMobil(), TarifBus()]
    print("\nPerbandingan Tarif jarak 12 km")
    for moda in moda_list:
        print(f"- {moda.nama_moda:<8}: Rp.{moda.hitung(12):,}")

if __name__ == "__main__":
    jalankan_simulasi()