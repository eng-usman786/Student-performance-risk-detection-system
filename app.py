"""Flask app: CRUD + ML risk assessment for Pakistani Student Management System."""
from flask import Flask, render_template, request, redirect, url_for, flash
from manager import StudentManager, ValidationError, DEPARTMENTS, GRADE_LEVELS, CITIES
from ml.predictor import predict_grade_risk, is_ready, load_error
from ml.form_fields import ASSESSMENT_FIELDS

app = Flask(__name__)
app.secret_key = "pk-student-mgmt-secret-2024"

manager = StudentManager()


# ── Student List ──────────────────────────────────────────────────────────────
@app.route("/")
def index():
    query = request.args.get("q", "").strip()
    students = manager.search(query) if query else manager.all()
    return render_template("index.html", students=students, query=query)


# ── Add Student ───────────────────────────────────────────────────────────────
@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        try:
            student = manager.add(request.form.to_dict())
            flash(f"Student '{student.name}' added successfully!", "success")
            return redirect(url_for("index"))
        except ValidationError as e:
            flash(str(e), "danger")
    return render_template(
        "student_form.html",
        action="Add",
        departments=DEPARTMENTS,
        grade_levels=GRADE_LEVELS,
        cities=CITIES,
        form_data=request.form,
    )


# ── Edit Student ──────────────────────────────────────────────────────────────
@app.route("/edit/<student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    try:
        student = manager.get_or_raise(student_id)
    except ValidationError as e:
        flash(str(e), "danger")
        return redirect(url_for("index"))

    if request.method == "POST":
        try:
            manager.update(student_id, request.form.to_dict())
            flash("Student updated successfully!", "success")
            return redirect(url_for("index"))
        except ValidationError as e:
            flash(str(e), "danger")

    return render_template(
        "student_form.html",
        action="Edit",
        student=student,
        departments=DEPARTMENTS,
        grade_levels=GRADE_LEVELS,
        cities=CITIES,
        form_data=student.to_dict(),
    )


# ── Delete Student ────────────────────────────────────────────────────────────
@app.route("/delete/<student_id>", methods=["POST"])
def delete_student(student_id):
    try:
        manager.delete(student_id)
        flash("Student deleted.", "warning")
    except ValidationError as e:
        flash(str(e), "danger")
    return redirect(url_for("index"))


# ── Risk Assessment ───────────────────────────────────────────────────────────
@app.route("/assess/<student_id>", methods=["GET", "POST"])
def assess(student_id):
    try:
        student = manager.get_or_raise(student_id)
    except ValidationError as e:
        flash(str(e), "danger")
        return redirect(url_for("index"))

    if not is_ready():
        flash(f"ML model not available: {load_error()}", "danger")
        return redirect(url_for("index"))

    result = None
    if request.method == "POST":
        try:
            form_data = request.form.to_dict()
            label, probs = predict_grade_risk(form_data)
            manager.save_risk(student_id, label, probs)
            student = manager.get_or_raise(student_id)
            result = {"label": label, "probs": probs}
            flash(f"Risk assessment complete: {label.upper()}", "info")
        except Exception as e:
            flash(f"Prediction error: {e}", "danger")

    return render_template(
        "assess.html",
        student=student,
        fields=ASSESSMENT_FIELDS,
        result=result,
        form_data=request.form if request.method == "POST" else {},
    )


if __name__ == "__main__":
    app.run(debug=True)
