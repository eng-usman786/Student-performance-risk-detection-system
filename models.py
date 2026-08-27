"""Student dataclass for Pakistani Student Management System."""
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Student:
    # ── Core CRUD fields ──────────────────────────────────────────────────────
    student_id: str
    name: str
    department: str          # e.g. "Science", "Arts", "Commerce", "Computer Science"
    grade_level: str         # "Matric" / "Intermediate (FSc/FA/ICS/ICom)" / "O-Level" / "A-Level"
    school: str              # school/college name
    city: str                # e.g. Lahore, Karachi, Islamabad
    gender: str              # M / F
    age: int
    guardian: str            # mother / father / other
    address: str             # U (Urban) / R (Rural)
    internet: str            # yes / no

    # ── ML result fields (optional, set after risk assessment) ────────────────
    risk_label: Optional[str] = None          # good / fair / poor
    risk_probabilities: Optional[dict] = field(default=None)  # {label: prob}

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "department": self.department,
            "grade_level": self.grade_level,
            "school": self.school,
            "city": self.city,
            "gender": self.gender,
            "age": self.age,
            "guardian": self.guardian,
            "address": self.address,
            "internet": self.internet,
            "risk_label": self.risk_label,
            "risk_probabilities": self.risk_probabilities,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        return cls(
            student_id=data["student_id"],
            name=data["name"],
            department=data["department"],
            grade_level=data["grade_level"],
            school=data["school"],
            city=data["city"],
            gender=data["gender"],
            age=int(data["age"]),
            guardian=data["guardian"],
            address=data["address"],
            internet=data["internet"],
            risk_label=data.get("risk_label"),
            risk_probabilities=data.get("risk_probabilities"),
        )
