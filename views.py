from django.shortcuts import render

# ---- EDIT THESE TWO LINES WITH YOUR OWN DETAILS ----
STUDENT_NAME = "SHRISHANTH S"
REGISTER_NUMBER = "26007816"
# -----------------------------------------------------

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# Each row: (time slot, [(text, colspan), ...]).  The colspans in a row add up to 5.
# This is the sample timetable from the question paper. Replace it with YOUR timetable.
ROWS = [
    ("8-10",  [("FREE SLOT", 3), ("PHY", 1), ("CHE", 1)]),
    ("10-12", [("GER", 1), ("FREE SLOT", 1), ("FWAD", 1), ("FWAD", 1), ("PHY", 1)]),
    ("12-1",  [("L U N C H", 5)]),
    ("1-3",   [("FREE SLOT", 2), ("MAT", 1), ("MAT", 1), ("SS", 1)]),
    ("3-5",   [("FREE SLOT", 2), ("GER", 1), ("CHE", 1), ("FWAD", 1)]),
]

SUBJECTS = [
    (1, "19AI414", "Fundamentals of Web Application Development (FWAD)"),
    (2, "19EN612", "German Basic (GER)"),
    (3, "19PH206", "Physics for Information Technology (PHY)"),
    (4, "19CY205", "Principles of Chemistry in Engineering (CHE)"),
    (5, "19MA201", "Calculus and Matrix Algebra (MAT)"),
    (6, "19EY701", "Soft Skills (SS)"),
]


def slot_timetable(request):
    context = {
        "student_name": STUDENT_NAME,
        "register_number": REGISTER_NUMBER,
        "days": DAYS,
        "rows": ROWS,
        "subjects": SUBJECTS,
    }
    return render(request, "timetable/slot_timetable.html", context)
