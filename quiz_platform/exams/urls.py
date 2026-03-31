from django.urls import path
from . import views

urlpatterns = [

    # =========================
    # Teacher URLs
    # =========================

    path("create-quiz/", views.create_quiz, name="create_quiz"),

    path(
        "add-question/<int:quiz_id>/",
        views.add_question,
        name="add_question"
    ),

    path(
        "teacher-quizzes/",
        views.teacher_quizzes,
        name="teacher_quizzes"
    ),


    # =========================
    # Student URLs
    # =========================

    path(
        "student-quizzes/",
        views.student_quizzes,
        name="student_quizzes"
    ),

    path(
        "attempt/<int:quiz_id>/",
        views.attempt_quiz,
        name="attempt_quiz"
    ),

]