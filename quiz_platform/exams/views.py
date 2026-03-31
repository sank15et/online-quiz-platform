from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Quiz, Question, Option, Attempt, Answer


# ===============================
# CREATE QUIZ (Teacher)
# ===============================
@login_required
def create_quiz(request):

    if request.method == "POST":

        title = request.POST.get("title")
        description = request.POST.get("description")
        duration = request.POST.get("duration")

        quiz = Quiz.objects.create(
            title=title,
            description=description,
            duration=duration,
            teacher=request.user
        )

        return redirect("add_question", quiz_id=quiz.id)

    return render(request, "dashboard/create_quiz.html")


# ===============================
# ADD QUESTION (Teacher)
# ===============================
@login_required
def add_question(request, quiz_id):

    quiz = get_object_or_404(Quiz, id=quiz_id)

    if request.method == "POST":

        question_text = request.POST.get("question")

        option1 = request.POST.get("option1")
        option2 = request.POST.get("option2")
        option3 = request.POST.get("option3")
        option4 = request.POST.get("option4")

        correct = request.POST.get("correct")

        question = Question.objects.create(
            quiz=quiz,
            text=question_text
        )

        Option.objects.create(
            question=question,
            text=option1,
            is_correct=(correct == "1")
        )

        Option.objects.create(
            question=question,
            text=option2,
            is_correct=(correct == "2")
        )

        Option.objects.create(
            question=question,
            text=option3,
            is_correct=(correct == "3")
        )

        Option.objects.create(
            question=question,
            text=option4,
            is_correct=(correct == "4")
        )

        return redirect("add_question", quiz_id=quiz.id)

    return render(request, "exams/add_question.html", {"quiz": quiz})


# ===============================
# TEACHER QUIZ LIST
# ===============================
@login_required
def teacher_quiz_list(request):

    quizzes = Quiz.objects.filter(
        teacher=request.user
    ).order_by("-created_at")

    return render(
        request,
        "dashboard/teacher_quiz_list.html",
        {"quizzes": quizzes}
    )


# ===============================
# TEACHER MY QUIZZES
# ===============================
@login_required
def teacher_quizzes(request):

    quizzes = Quiz.objects.filter(
        teacher=request.user
    )

    return render(
        request,
        "exams/my_quizzes.html",
        {"quizzes": quizzes}
    )


# ===============================
# STUDENT QUIZ LIST
# ===============================
@login_required
def student_quizzes(request):

    # Get all quizzes
    quizzes = Quiz.objects.all()

    # Get quiz IDs already attempted by this student
    attempted_quiz_ids = Attempt.objects.filter(
        student=request.user
    ).values_list('quiz_id', flat=True)

    # Send both quizzes and attempted quiz IDs to template
    return render(
        request,
        "exams/student_quizzes.html",
        {
            "quizzes": quizzes,
            "attempted_quiz_ids": list(attempted_quiz_ids)
        }
    )


# ===============================
# ATTEMPT QUIZ (Student)
# ===============================
@login_required
def attempt_quiz(request, quiz_id):

    quiz = get_object_or_404(Quiz, id=quiz_id)

    # 🔒 Check if student already attempted this quiz
    existing_attempt = Attempt.objects.filter(
        student=request.user,
        quiz=quiz
    ).first()

    # If already attempted → block access
    if existing_attempt:
        return render(
            request,
            "exams/already_attempted.html",
            {
                "quiz": quiz,
                "attempt": existing_attempt
            }
        )

    # Get all questions
    questions = quiz.questions.prefetch_related("options").all()

    # If form submitted
    if request.method == "POST":

        score = 0
        total = questions.count()

        # ✅ Create attempt ONLY when submitting
        attempt = Attempt.objects.create(
            student=request.user,
            quiz=quiz,
            total=total
        )

        # Save answers and calculate score
        for question in questions:

            selected_option_id = request.POST.get(
                f"question_{question.id}"
            )

            if selected_option_id:

                selected_option = get_object_or_404(
                    Option,
                    id=selected_option_id
                )

                Answer.objects.create(
                    attempt=attempt,
                    question=question,
                    selected_option=selected_option
                )

                if selected_option.is_correct:
                    score += 1

        # Calculate percentage safely
        percentage = (score / total) * 100 if total > 0 else 0

        # Save results
        attempt.score = score
        attempt.percentage = percentage
        attempt.save()

        return render(
            request,
            "exams/result.html",
            {
                "attempt": attempt,
                "score": score,
                "total": total,
                "percentage": percentage
            }
        )

    # First time opening quiz
    return render(
        request,
        "exams/attempt_quiz.html",
        {
            "quiz": quiz,
            "questions": questions
        }
    )


# ===============================
# VIEW RESULT AGAIN
# ===============================
@login_required
def quiz_result(request, attempt_id):

    attempt = get_object_or_404(
        Attempt,
        id=attempt_id,
        student=request.user
    )

    return render(
        request,
        "exams/result.html",
        {
            "attempt": attempt,
            "score": attempt.score,
            "total": attempt.total,
            "percentage": attempt.percentage
        }
    )