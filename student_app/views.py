from django.db.models import Avg
from django.shortcuts import get_object_or_404, redirect, render
from .models import Score, Student, Subject


def _sidebar_context():
    return {"students": Student.objects.all().order_by("id")}


def calculate_grade(avg_score):
    if avg_score >= 80:
        return "A"
    if avg_score >= 60:
        return "B"
    return "C"


def main_view(request):
    context = _sidebar_context()
    return render(request, "student_app/main.html", context)


def student_detail_view(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    show_scores = request.GET.get("show_scores") == "true"

    score_rows = []
    if show_scores:
        for subject in Subject.objects.all().order_by("id"):
            score_obj, _ = Score.objects.get_or_create(
                student=student,
                subject=subject,
                defaults={"score": 0},
            )
            avg_raw = Score.objects.filter(subject=subject).aggregate(Avg("score"))["score__avg"]
            avg_score = round(avg_raw) if avg_raw is not None else 0
            score_rows.append(
                {
                    "subject_name": subject.name,
                    "score": score_obj.score,
                    "avg_score": avg_score,
                    "grade": calculate_grade(avg_score),
                }
            )

    context = _sidebar_context()
    context.update(
        {
            "selected_student": student,
            "show_scores": show_scores,
            "score_rows": score_rows,
        }
    )
    return render(request, "student_app/student_detail.html", context)


def subject_manage_view(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        professor = request.POST.get("professor", "").strip() or "미정"
        textbook = request.POST.get("textbook", "").strip() or "미정"
        class_time = request.POST.get("class_time", "").strip() or "미정"

        if name:
            subject, created = Subject.objects.get_or_create(
                name=name,
                defaults={
                    "professor": professor,
                    "textbook": textbook,
                    "class_time": class_time,
                },
            )
            if created:
                for student in Student.objects.all():
                    Score.objects.get_or_create(
                        student=student,
                        subject=subject,
                        defaults={"score": 0},
                    )
        return redirect("subject_manage")

    context = _sidebar_context()
    context["subjects"] = Subject.objects.all().order_by("id")
    return render(request, "student_app/subject_manage.html", context)


def subject_detail_view(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    context = _sidebar_context()
    context["subject"] = subject
    return render(request, "student_app/subject_detail.html", context)


def subject_delete_view(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    if request.method == "POST":
        subject.delete()
    return redirect("subject_manage")


def student_create_view(request):
    subjects = Subject.objects.all().order_by("id")
    if request.method == "POST":
        student_id = request.POST.get("student_id", "").strip()
        name = request.POST.get("name", "").strip()
        department = request.POST.get("department", "").strip()
        gender = request.POST.get("gender", "남").strip()

        if student_id and name and department:
            student = Student.objects.create(
                student_id=student_id,
                name=name,
                department=department,
                gender=gender,
            )
            for subject in subjects:
                raw_score = request.POST.get(f"score_{subject.id}", "0")
                try:
                    score_val = int(raw_score)
                except ValueError:
                    score_val = 0
                Score.objects.create(student=student, subject=subject, score=score_val)
            return redirect("student_detail", student_id=student.id)

    context = _sidebar_context()
    context["subjects"] = subjects
    return render(request, "student_app/student_form.html", context)