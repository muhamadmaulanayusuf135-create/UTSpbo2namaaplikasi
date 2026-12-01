# presentation/controllers/student_controller.py
from usecases.student_usecase import StudentUseCase
from presentation.views.student_view import StudentView


class StudentController:
    def __init__(self, usecase: StudentUseCase, view: StudentView):
        self.usecase = usecase
        self.view = view
        self.view.set_controller(self)

    def load_students(self):
        try:
            students = self.usecase.list_students()
            self.view.display_students(students)
        except Exception as e:
            self.view.show_error("Error", f"Gagal memuat data: {e}")

    def add_student(self):
        try:
            nim, nama, jurusan, ipk = self.view.get_inputs()
            if self.usecase.create_student(nim, nama, jurusan, ipk):
                self.view.show_info("Sukses", "Data mahasiswa berhasil ditambahkan!")
                self.view.clear_inputs()
                self.load_students()
        except Exception as e:
            self.view.show_error("Error", str(e))

    def update_student(self):
        try:
            student_id = self.view.get_selected_id()
            nim, nama, jurusan, ipk = self.view.get_inputs()
            if self.usecase.update_student(student_id, nim, nama, jurusan, ipk):
                self.view.show_info("Sukses", "Data mahasiswa berhasil diubah!")
                self.view.clear_inputs()
                self.load_students()
        except Exception as e:
            self.view.show_error("Error", str(e))

    def delete_student(self):
        try:
            student_id = self.view.get_selected_id()
            nim, nama, _, _ = self.view.get_inputs()
            if not student_id:
                self.view.show_error("Error", "Pilih data mahasiswa pada tabel terlebih dahulu!")
                return

            yakin = self.view.ask_confirm(
                "Konfirmasi Hapus",
                f"Yakin ingin menghapus data mahasiswa:\n{nim} - {nama}?",
            )
            if not yakin:
                return

            if self.usecase.delete_student(student_id):
                self.view.show_info("Sukses", "Data mahasiswa berhasil dihapus!")
                self.view.clear_inputs()
                self.load_students()
        except Exception as e:
            self.view.show_error("Error", str(e))