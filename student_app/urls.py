from django.urls import path
from . import views

urlpatterns = [
    path("", views.main_view, name="main"),
    path("students/<int:student_id>/", views.student_detail_view, name="student_detail"),
    path("students/new/", views.student_create_view, name="student_create"),
    path("subjects/", views.subject_manage_view, name="subject_manage"),
    path("subjects/<int:subject_id>/", views.subject_detail_view, name="subject_detail"),
    path("subjects/<int:subject_id>/delete/", views.subject_delete_view, name="subject_delete"),
]