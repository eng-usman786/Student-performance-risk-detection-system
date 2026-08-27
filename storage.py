"""JSONStorage: reads/writes data/students.json."""
import json
import os
from models import Student

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "students.json")


class JSONStorage:
    def __init__(self, path: str = DATA_PATH):
        self.path = path
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        if not os.path.exists(self.path):
            self._write({})

    def _read(self) -> dict:
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: dict):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def all(self) -> list[Student]:
        raw = self._read()
        return [Student.from_dict(v) for v in raw.values()]

    def get(self, student_id: str) -> Student | None:
        raw = self._read()
        if student_id in raw:
            return Student.from_dict(raw[student_id])
        return None

    def save(self, student: Student):
        raw = self._read()
        raw[student.student_id] = student.to_dict()
        self._write(raw)

    def delete(self, student_id: str) -> bool:
        raw = self._read()
        if student_id not in raw:
            return False
        del raw[student_id]
        self._write(raw)
        return True

    def exists(self, student_id: str) -> bool:
        return student_id in self._read()
