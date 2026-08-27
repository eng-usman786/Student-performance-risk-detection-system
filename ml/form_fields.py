"""
Single source of truth for the risk-assessment form fields.
Adapted for Pakistani school system (Matric/Intermediate grading 0-20 scale,
Pakistani subjects, and local context).
"""

SUBJECTS = [
    "Mathematics",
    "Physics",
    "Chemistry",
    "Biology",
    "English",
    "Urdu",
    "Islamiyat",
    "Pakistan Studies",
    "Computer Science",
]

ASSESSMENT_FIELDS = [
    # ── Subject & Grades ──────────────────────────────────────────────────────
    {
        "name": "subject",
        "label": "Subject",
        "type": "select",
        "choices": SUBJECTS,
        "required": True,
    },
    {
        "name": "G1",
        "label": "1st Term Marks (0–20)",
        "type": "number",
        "min": 0,
        "max": 20,
        "required": True,
    },
    {
        "name": "G2",
        "label": "2nd Term Marks (0–20)",
        "type": "number",
        "min": 0,
        "max": 20,
        "required": True,
    },
    # ── Family Background ─────────────────────────────────────────────────────
    {
        "name": "Medu",
        "label": "Mother's Education",
        "type": "select",
        "choices": ["0 - None", "1 - Primary", "2 - Middle", "3 - Matric", "4 - Graduate+"],
        "required": True,
    },
    {
        "name": "Fedu",
        "label": "Father's Education",
        "type": "select",
        "choices": ["0 - None", "1 - Primary", "2 - Middle", "3 - Matric", "4 - Graduate+"],
        "required": True,
    },
    {
        "name": "Mjob",
        "label": "Mother's Occupation",
        "type": "select",
        "choices": ["teacher", "health", "services", "other"],
        "required": True,
    },
    {
        "name": "Fjob",
        "label": "Father's Occupation",
        "type": "select",
        "choices": ["teacher", "health", "services", "other"],
        "required": True,
    },
    # ── Study Habits ──────────────────────────────────────────────────────────
    {
        "name": "studytime",
        "label": "Weekly Study Time",
        "type": "select",
        "choices": ["1 - <2 hrs", "2 - 2–5 hrs", "3 - 5–10 hrs", "4 - >10 hrs"],
        "required": True,
    },
    {
        "name": "failures",
        "label": "Past Class Failures (0–3)",
        "type": "number",
        "min": 0,
        "max": 3,
        "required": True,
    },
    {
        "name": "absences",
        "label": "Number of Absences (0–30)",
        "type": "number",
        "min": 0,
        "max": 30,
        "required": True,
    },
    # ── Support ───────────────────────────────────────────────────────────────
    {
        "name": "schoolsup",
        "label": "Extra School Support",
        "type": "select",
        "choices": ["yes", "no"],
        "required": True,
    },
    {
        "name": "famsup",
        "label": "Family Educational Support",
        "type": "select",
        "choices": ["yes", "no"],
        "required": True,
    },
    {
        "name": "paid",
        "label": "Extra Paid Tuition (Academy/Tutor)",
        "type": "select",
        "choices": ["yes", "no"],
        "required": True,
    },
    # ── Lifestyle ─────────────────────────────────────────────────────────────
    {
        "name": "internet",
        "label": "Internet at Home",
        "type": "select",
        "choices": ["yes", "no"],
        "required": True,
    },
    {
        "name": "famrel",
        "label": "Family Relations Quality (1–5)",
        "type": "number",
        "min": 1,
        "max": 5,
        "required": True,
    },
    {
        "name": "goout",
        "label": "Going Out with Friends (1–5)",
        "type": "number",
        "min": 1,
        "max": 5,
        "required": True,
    },
    {
        "name": "health",
        "label": "Current Health Status (1–5)",
        "type": "number",
        "min": 1,
        "max": 5,
        "required": True,
    },
    {
        "name": "higher",
        "label": "Wants Higher Education",
        "type": "select",
        "choices": ["yes", "no"],
        "required": True,
    },
]
