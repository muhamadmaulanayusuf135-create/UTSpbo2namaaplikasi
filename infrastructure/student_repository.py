# infrastructure/student_repository.py
import requests
from domain.entities import Mahasiswa


class StudentRepository:
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def get_all(self) -> list[Mahasiswa]:
        response = requests.get(self.base_url, timeout=self.timeout)
        response.raise_for_status()
        items = response.json()
        return [Mahasiswa.from_dict(item) for item in items]

    def add(self, mhs: Mahasiswa) -> bool:
        response = requests.post(
            self.base_url,
            json=mhs.to_dict(),
            timeout=self.timeout,
        )
        response.raise_for_status()
        return True

    def update(self, mhs: Mahasiswa) -> bool:
        if not mhs.id:
            raise ValueError("ID data mahasiswa tidak ditemukan untuk proses update.")
        url = f"{self.base_url}/{mhs.id}"
        response = requests.put(
            url,
            json=mhs.to_dict(),
            timeout=self.timeout,
        )
        response.raise_for_status()
        return True

    def delete(self, student_id: str) -> bool:
        url = f"{self.base_url}/{student_id}"
        response = requests.delete(url, timeout=self.timeout)
        response.raise_for_status()
        return True