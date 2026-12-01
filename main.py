# main.py
from infrastructure.student_repository import StudentRepository
from usecases.student_usecase import StudentUseCase
from presentation.views.student_view import StudentView
from presentation.controllers.student_controller import StudentController
API_URL = "https://6b0cdbc9895470b8a15f630b.mockapi.io/mahasiswa"

def main():
    # 1. Initialize Infrastructure (Database & Repository)
    repo = StudentRepository(base_url=API_URL)
    
    # 2. Initialize Use Case
    usecase = StudentUseCase(repo)
    
    # 3. Initialize Presentation (View & Controller)
    view = StudentView()
    controller = StudentController(usecase, view)
    
    # 4. Load Initial Data & Run
    controller.load_students()
    view.mainloop()

if __name__ == "__main__":
    main()