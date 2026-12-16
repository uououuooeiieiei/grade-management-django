from django.db import models


class Student(models.Model):
    GENDER_CHOICES = [
        ("남", "남"),
        ("여", "여"),
    ]

    student_id = models.CharField(max_length=20, unique=True, verbose_name="학번")
    name = models.CharField(max_length=50, verbose_name="이름")
    department = models.CharField(max_length=100, verbose_name="학과")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, verbose_name="성별")

    def __str__(self):
        return f"{self.name} ({self.student_id})"


class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="과목명")
    professor = models.CharField(max_length=50, default="미정", verbose_name="담당교수")
    textbook = models.CharField(max_length=100, default="미정", verbose_name="교재명")
    class_time = models.CharField(max_length=100, default="미정", verbose_name="수업시간")

    def __str__(self):
        return self.name


class Score(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="scores")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="scores")
    score = models.IntegerField(default=0, verbose_name="성적")

    class Meta:
        unique_together = ("student", "subject")

    def __str__(self):
        return f"{self.student.name} - {self.subject.name}: {self.score}"