class DompetDigital:
    jumlah_dompet = 0

    def __init__(self, pemilik: str, saldo_awal: float = 0):
        if not self.validasi_nominal(saldo_awal) and saldo_awal != 0:
            raise ValueError("Saldo awal tidak boleh negatif.")
        self._pemilik = pemilik
        self.__saldo = float(saldo_awal)
        DompetDigital.jumlah_dompet += 1

    @staticmethod
    def validasi_nominal(jumlah: float) -> bool:
        return isinstance(jumlah, (int, float)) and jumlah > 0

    @property
    def pemilik(self) -> str:
        return self._pemilik

    def setor(self, jumlah: float) -> float:
        if not self.validasi_nominal(jumlah):
            raise ValueError("Nominal setoran harus lebih dari 0.")
        self.__saldo += float(jumlah)
        return self.__saldo

    def tarik(self, jumlah: float) -> float:
        if not self.validasi_nominal(jumlah):
            raise ValueError("Nominal penarikan harus lebih dari 0.")
        elif jumlah > self.__saldo:
            raise ValueError(f"Saldo Anda tidak mencukupi. Saldo saat ini: {self.__saldo}."
                             f"Jumlah yang ingin ditarik: {jumlah}")
        self.__saldo -= jumlah
        return self.__saldo# catatan sementara
