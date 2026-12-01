# usecases/student_usecase.py
from domain.entities import Mahasiswa
from infrastructure.student_repository import StudentRepository


class StudentUseCase:
    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def _validate_and_build(
        self,
        nim: str,
        nama: str,
        jurusan: str,
        ipk: str | float,
        student_id: str | None = None,
    ) -> Mahasiswa:
        nim_clean = str(nim).strip()
        nama_clean = str(nama).strip()
        jurusan_clean = str(jurusan).strip()
        ipk_str = str(ipk).strip().replace(",", ".")

        if not nim_clean or not nama_clean or not jurusan_clean or not ipk_str:
            raise ValueError("Semua field (NIM, Nama, Jurusan, IPK) wajib diisi!")

        try:
            ipk_val = float(ipk_str)
        except ValueError as exc:
            raise ValueError("IPK harus berupa angka (contoh: 3.75).") from exc

        if ipk_val < 0.0 or ipk_val > 4.0:
            raise ValueError("IPK harus berada di rentang 0.00 sampai 4.00.")

        return Mahasiswa(
            id=student_id,
            nim=nim_clean,
            nama=nama_clean,
            jurusan=jurusan_clean,
            ipk=round(ipk_val, 2),
        )

    def list_students(self) -> list[Mahasiswa]:
        return self.repository.get_all()

    def create_student(self, nim: str, nama: str, jurusan: str, ipk: str | float) -> bool:
        mhs = self._validate_and_build(nim, nama, jurusan, ipk)
        return self.repository.add(mhs)

    def update_student(
        self,
        student_id: str,
        nim: str,
        nama: str,
        jurusan: str,
        ipk: str | float,
    ) -> bool:
        if not student_id:
            raise ValueError("Pilih data mahasiswa pada tabel terlebih dahulu!")
        mhs = self._validate_and_build(nim, nama, jurusan, ipk, student_id=student_id)
        return self.repository.update(mhs)

    def delete_student(self, student_id: str) -> bool:
        if not student_id:
            raise ValueError("Pilih data mahasiswa pada tabel terlebih dahulu!")
        return self.repository.delete(student_id)