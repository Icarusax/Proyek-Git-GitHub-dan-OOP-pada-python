from abc import ABC, abstractmethod

class Tarif(ABC):
    def __init__(self, nama_moda: str, tarif_dasar: float, tarif_per_km: float):
        self.nama_moda = nama_moda
        self.tarif_dasar = tarif_dasar
        self.tarif_per_km = tarif_per_km

    @abstractmethod
    def hitung(self, jarak_km: float) -> float:
        pass

class TarifMotor(Tarif):
    def __init__(self):
        super().__init__(nama_moda="Motor", tarif_dasar=5000, tarif_per_km=2500)

    def hitung(self, jarak_km: float) -> float:
        return self.tarif_dasar + (self.tarif_per_km * jarak_km)

class TarifMobil(Tarif):
    def __init__(self):
        super().__init__(nama_moda="Mobil", tarif_dasar=10000, tarif_per_km=5000)

    def hitung(self, jarak_km: float) -> float:
        return self.tarif_dasar + (self.tarif_per_km * jarak_km)

class TarifBus(Tarif):
    def __init__(self):
        super().__init__(nama_moda="Bus", tarif_dasar=15000, tarif_per_km=1000)

    def hitung(self, jarak_km: float) -> float:
            return self.tarif_dasar + (self.tarif_per_km * jarak_km)