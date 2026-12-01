# presentation/views/student_view.py
import tkinter as tk
from tkinter import ttk, messagebox


class StudentView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistem Informasi Mahasiswa - Clean Architecture & REST API")
        self.geometry("780x470")
        self.controller = None
        self._id_by_iid: dict[str, str | None] = {}
        self._build_ui()

    def set_controller(self, controller):
        self.controller = controller

    def _build_ui(self):
        # Form Frame
        form_frame = ttk.LabelFrame(self, text=" Form Data Mahasiswa ", padding=10)
        form_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(form_frame, text="NIM:").grid(row=0, column=0, sticky="w", pady=2)
        self.ent_nim = ttk.Entry(form_frame, width=25)
        self.ent_nim.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(form_frame, text="Nama:").grid(row=0, column=2, sticky="w", pady=2)
        self.ent_nama = ttk.Entry(form_frame, width=30)
        self.ent_nama.grid(row=0, column=3, padx=5, pady=2)

        ttk.Label(form_frame, text="Jurusan:").grid(row=1, column=0, sticky="w", pady=2)
        self.ent_jurusan = ttk.Entry(form_frame, width=25)
        self.ent_jurusan.grid(row=1, column=1, padx=5, pady=2)

        ttk.Label(form_frame, text="IPK:").grid(row=1, column=2, sticky="w", pady=2)
        self.ent_ipk = ttk.Entry(form_frame, width=15)
        self.ent_ipk.grid(row=1, column=3, sticky="w", padx=5, pady=2)

        # Button Frame
        btn_frame = ttk.Frame(self, padding=5)
        btn_frame.pack(fill="x", padx=10)
        ttk.Button(btn_frame, text="Tambah", command=lambda: self.controller.add_student()).pack(
            side="left", padx=5
        )
        ttk.Button(btn_frame, text="Update", command=lambda: self.controller.update_student()).pack(
            side="left", padx=5
        )
        ttk.Button(btn_frame, text="Hapus", command=lambda: self.controller.delete_student()).pack(
            side="left", padx=5
        )
        ttk.Button(btn_frame, text="Reset", command=self.clear_inputs).pack(side="left", padx=5)

        # Table Frame
        table_frame = ttk.Frame(self, padding=10)
        table_frame.pack(fill="both", expand=True)
        columns = ("nim", "nama", "jurusan", "ipk")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        self.tree.heading("nim", text="NIM")
        self.tree.heading("nama", text="Nama")
        self.tree.heading("jurusan", text="Jurusan")
        self.tree.heading("ipk", text="IPK")
        self.tree.column("nim", width=130)
        self.tree.column("nama", width=250)
        self.tree.column("jurusan", width=220)
        self.tree.column("ipk", width=90, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def _on_row_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, "values")
            if values:
                self.set_inputs(values[0], values[1], values[2], values[3])

    def get_selected_id(self) -> str | None:
        selected = self.tree.focus()
        if not selected:
            return None
        return self._id_by_iid.get(selected)

    def get_inputs(self):
        return (
            self.ent_nim.get().strip(),
            self.ent_nama.get().strip(),
            self.ent_jurusan.get().strip(),
            self.ent_ipk.get().strip(),
        )

    def set_inputs(self, nim, nama, jurusan, ipk):
        self.ent_nim.delete(0, tk.END)
        self.ent_nim.insert(0, nim)
        self.ent_nama.delete(0, tk.END)
        self.ent_nama.insert(0, nama)
        self.ent_jurusan.delete(0, tk.END)
        self.ent_jurusan.insert(0, jurusan)
        self.ent_ipk.delete(0, tk.END)
        self.ent_ipk.insert(0, ipk)

    def clear_inputs(self):
        self.set_inputs("", "", "", "")

    def display_students(self, students):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self._id_by_iid.clear()

        for idx, mhs in enumerate(students):
            iid = f"row_{idx}"
            self._id_by_iid[iid] = mhs.id
            self.tree.insert(
                "",
                tk.END,
                iid=iid,
                values=(mhs.nim, mhs.nama, mhs.jurusan, f"{mhs.ipk:.2f}"),
            )

    def ask_confirm(self, title, message) -> bool:
        return messagebox.askyesno(title, message)

    def show_info(self, title, message):
        messagebox.showinfo(title, message)

    def show_error(self, title, message):
        messagebox.showerror(title, message)