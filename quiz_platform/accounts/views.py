from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib import messages
from exams.models import Quiz, Attempt

User = get_user_model()


# =========================
# HOME REDIRECT BASED ON ROLE
# =========================
def home_redirect(request):

    if request.user.is_authenticated:

        if request.user.role == "admin":
            return redirect("admin_dashboard")

        elif request.user.role == "teacher":
            return redirect("teacher_dashboard")

        elif request.user.role == "student":
            return redirect("student_dashboard")

    return redirect("home")


# =========================
# SECURE STUDENT REGISTRATION
# =========================
def register_view(request):

    # If already logged in → redirect
    if request.user.is_authenticated:
        return redirect("home_redirect")

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Validation
        if not username or not email or not password:
            messages.error(request, "All fields are required.")
            return redirect("register")

        # Check duplicate username
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        # Check duplicate email
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("register")

        # Create student user
        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role="student"
        )

        messages.success(
            request,
            "Account created successfully. Please login."
        )

        return redirect("login")

    return render(request, "accounts/register.html")


# =========================
# LOGIN VIEW
# =========================
def login_view(request):

    # If already logged in → redirect
    if request.user.is_authenticated:
        return redirect("home_redirect")

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            messages.success(
                request,
                f"Welcome {user.username}!"
            )

            return redirect("home_redirect")

        else:
            messages.error(
                request,
                "Invalid username or password"
            )

    return render(request, 'accounts/login.html')


# =========================
# LOGOUT VIEW
# =========================
def logout_view(request):

    logout(request)

    messages.success(
        request,
        "Logged out successfully"
    )

    return redirect("home")


# =========================
# ADMIN DASHBOARD
# =========================
@login_required
def admin_dashboard(request):

    if request.user.role != "admin":
        return redirect("home")

    total_teachers = User.objects.filter(
        role="teacher"
    ).count()

    total_students = User.objects.filter(
        role="student"
    ).count()

    total_exams = Quiz.objects.count()

    total_attempts = Attempt.objects.count()

    context = {
        "total_teachers": total_teachers,
        "total_students": total_students,
        "total_exams": total_exams,
        "total_attempts": total_attempts,
    }

    return render(
        request,
        "dashboard/admin_dashboard.html",
        context
    )


# =========================
# TEACHER DASHBOARD
# =========================
@login_required
def teacher_dashboard(request):

    if request.user.role != "teacher":
        return redirect("home")

    quizzes = Quiz.objects.filter(
        teacher=request.user
    )

    return render(
        request,
        'dashboard/teacher_dashboard.html',
        {"quizzes": quizzes}
    )


# =========================
# STUDENT DASHBOARD
# =========================
@login_required
def student_dashboard(request):

    if request.user.role != "student":
        return redirect("home")

    attempts = Attempt.objects.filter(
        student=request.user
    ).select_related("quiz")

    return render(
        request,
        'dashboard/student_dashboard.html',
        {"attempts": attempts}
    )


# =========================
# STUDENT ATTEMPT HISTORY
# =========================
@login_required
def student_attempt_history(request):

    attempts = Attempt.objects.filter(
        student=request.user
    ).select_related(
        "quiz",
        "quiz__teacher"
    ).order_by("-attempted_at")

    return render(
        request,
        "dashboard/student_attempt_history.html",
        {
            "attempts": attempts
        }
    )


# =========================
# ADMIN MANAGE TEACHERS
# =========================
@login_required
def manage_teachers(request):

    if request.user.role != "admin":
        return redirect("home")

    teachers = User.objects.filter(role="teacher")

    return render(
        request,
        "dashboard/manage_teachers.html",
        {"teachers": teachers}
    )


# =========================
# ADMIN MANAGE STUDENTS
# =========================
@login_required
def manage_students(request):

    if request.user.role != "admin":
        return redirect("home")

    students = User.objects.filter(role="student")

    return render(
        request,
        "dashboard/manage_students.html",
        {"students": students}
    )


# =========================
# ADMIN MANAGE EXAMS
# =========================
@login_required
def manage_exams(request):

    if request.user.role != "admin":
        return redirect("home")

    attempts = Attempt.objects.select_related(
        "student",
        "quiz",
        "quiz__teacher"
    ).order_by("-attempted_at")

    return render(
        request,
        "dashboard/manage_exams.html",
        {"attempts": attempts}
    )


# =========================
# ADMIN CREATE TEACHER
# =========================
@login_required
def create_teacher(request):

    if request.user.role != "admin":
        return redirect("home")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                "Username already exists!"
            )

            return redirect("create_teacher")

        User.objects.create_user(
            username=username,
            password=password,
            role="teacher"
        )

        messages.success(
            request,
            "Teacher created successfully!"
        )

        return redirect("manage_teachers")

    return render(
        request,
        "dashboard/create_teacher.html"
    )


# =========================
# ADMIN TOGGLE USER STATUS
# =========================
@login_required
def toggle_user_status(request, user_id):

    if request.user.role != "admin":
        return redirect("home")

    user = User.objects.get(id=user_id)

    user.is_active = not user.is_active
    user.save()

    return redirect(
        request.META.get("HTTP_REFERER", "home")
    )


# =========================
# ADMIN DELETE USER
# =========================
@login_required
def delete_user(request, user_id):

    if request.user.role != "admin":
        return redirect("home")

    user = User.objects.get(id=user_id)

    if user.role != "admin":
        user.delete()

    return redirect(
        request.META.get("HTTP_REFERER", "home")
    )