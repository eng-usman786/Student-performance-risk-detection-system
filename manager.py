"""StudentManager: all business logic for add/search/update/delete."""
from models import Student
from storage import JSONStorage

DEPARTMENTS = ["Science", "Arts", "Commerce", "Computer Science", "Medical"]
GRADE_LEVELS = [
    "Matric (9th)",
    "Matric (10th)",
    "Intermediate (11th)",
    "Intermediate (12th)",
    "O-Level",
    "A-Level",
]
CITIES = [
    "Lahore", "Karachi", "Islamabad", "Rawalpindi", "Faisalabad",
    "Multan", "Peshawar", "Quetta", "Sialkot", "Hyderabad",
    "Gujranwala", "Bahawalpur", "Sargodha", "Other",
]


class ValidationError(Exception):
    pass


class StudentManager:
    def __init__(self, storage: JSONStorage = None):
        self.storage = storage or JSONStorage()

    # ── helpers ──────────────────────────────────────────────────────────────
    def _validate(self, data: dict, is_new: bool = True):
        required = ["student_id", "name", "department", "grade_level",
                    "school", "city", "gender", "age", "guardian",
                    "address", "internet"]
        for field in required:
            if not data.get(field, "").strip() if isinstance(data.get(field), str) else data.get(field) is None:
                raise ValidationError(f"'{field}' is required.")

        if is_new and self.storage.exists(data["student_id"]):
            raise ValidationError(f"Student ID '{data['student_id']}' already exists.")

        try:
            age = int(data["age"])
            if not 5 <= age <= 30:
                raise ValidationError("Age must be between 5 and 30 for school/college students.")
        except (ValueError, TypeError):
            raise ValidationError("Age must be a valid integer.")

        if data["department"] not in DEPARTMENTS:
            raise ValidationError(f"Invalid department. Choose from: {', '.join(DEPARTMENTS)}")

        if data["gender"] not in ("M", "F"):
            raise ValidationError("Gender must be M or F.")

        if data["address"] not in ("U", "R"):
            raise ValidationError("Address must be U (Urban) or R (Rural).")

        if data["internet"] not in ("yes", "no"):
            raise ValidationError("Internet must be 'yes' or 'no'.")

        if data["guardian"] not in ("mother", "father", "other"):
            raise ValidationError("Guardian must be mother, father, or other.")

    def add(self, data: dict) -> Student:
        self._validate(data, is_new=True)
        student = Student(
            student_id=data["student_id"].strip(),
            name=data["name"].strip(),
            department=data["department"],
            grade_level=data["grade_level"],
            school=data["school"].strip(),
            city=data["city"],
            gender=data["gender"],
            age=int(data["age"]),
            guardian=data["guardian"],
            address=data["address"],
            internet=data["internet"],
        )
        self.storage.save(student)
        return student

    def update(self, student_id: str, data: dict) -> Student:
        student = self.get_or_raise(student_id)
        data["student_id"] = student_id
        self._validate(data, is_new=False)
        student.name = data["name"].strip()
        student.department = data["department"]
        student.grade_level = data["grade_level"]
        student.school = data["school"].strip()
        student.city = data["city"]
        student.gender = data["gender"]
        student.age = int(data["age"])
        student.guardian = data["guardian"]
        student.address = data["address"]
        student.internet = data["internet"]
        self.storage.save(student)
        return student

    def delete(self, student_id: str):
        if not self.storage.delete(student_id):
            raise ValidationError(f"Student '{student_id}' not found.")

    def get_or_raise(self, student_id: str) -> Student:
        student = self.storage.get(student_id)
        if not student:
            raise ValidationError(f"Student '{student_id}' not found.")
        return student

    def all(self) -> list[Student]:
        return self.storage.all()

    def search(self, query: str) -> list[Student]:
        q = query.strip().lower()
        if not q:
            return self.all()
        return [
            s for s in self.all()
            if q in s.student_id.lower() or q in s.name.lower()
        ]

    def save_risk(self, student_id: str, label: str, probs: dict):
        student = self.get_or_raise(student_id)
        student.risk_label = label
        student.risk_probabilities = probs
        self.storage.save(student)
