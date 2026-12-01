# domain/entities.py
class Mahasiswa:
    def __init__(
        self,
        nim: str,
        nama: str,
        jurusan: str,
        ipk: float,
        id: str | None = None,
    ):
        self.id = id
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def to_dict(self) -> dict:
        data = {
            "nim": self.nim,
            "nama": self.nama,
            "jurusan": self.jurusan,
            "ipk": self.ipk,
        }
        if self.id is not None:
            data["id"] = str(self.id)
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Mahasiswa":
        raw_ipk = data.get("ipk", 0.0)
        try:
            ipk_val = float(raw_ipk)
        except (TypeError, ValueError):
            ipk_val = 0.0

        raw_id = data.get("id")
        return cls(
            id=str(raw_id) if raw_id is not None else None,
            nim=str(data.get("nim", "")),
            nama=str(data.get("nama", "")),
            jurusan=str(data.get("jurusan", "")),
            ipk=ipk_val,
        )