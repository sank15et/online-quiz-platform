from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [

    # =========================
    # Authentication
    # =========================

    path(
        'register/',
        views.register_view,
        name='register'
    ),

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),


    # =========================
    # Dashboards
    # =========================

    path(
        'admin-dashboard/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),

    path(
        'teacher-dashboard/',
        views.teacher_dashboard,
        name='teacher_dashboard'
    ),

    path(
        'student-dashboard/',
        views.student_dashboard,
        name='student_dashboard'
    ),

    path(
        'student-attempt-history/',
        views.student_attempt_history,
        name='student_attempt_history'
    ),


    # =========================
    # Admin management
    # =========================

    path(
        "manage-teachers/",
        views.manage_teachers,
        name="manage_teachers"
    ),

    path(
        "manage-students/",
        views.manage_students,
        name="manage_students"
    ),

    path(
        "manage-exams/",
        views.manage_exams,
        name="manage_exams"
    ),

    path(
        "create-teacher/",
        views.create_teacher,
        name="create_teacher"
    ),

    path(
        "toggle-user/<int:user_id>/",
        views.toggle_user_status,
        name="toggle_user"
    ),

    path(
        "delete-user/<int:user_id>/",
        views.delete_user,
        name="delete_user"
    ),

    # Password Reset URLs

    path(
    'forgot-password/',
    auth_views.PasswordResetView.as_view(
        template_name='accounts/forgot_password.html'
    ),
    name='forgot_password'
    ),

    path(
    'forgot-password-sent/',
    auth_views.PasswordResetDoneView.as_view(
        template_name='accounts/forgot_password_sent.html'
    ),
    name='password_reset_done'
    ),

    path(
    'reset/<uidb64>/<token>/',
    auth_views.PasswordResetConfirmView.as_view(
        template_name='accounts/reset_password.html'
    ),
    name='password_reset_confirm'
    ),

    path(
    'reset-complete/',
    auth_views.PasswordResetCompleteView.as_view(
        template_name='accounts/reset_password_complete.html'
    ),
    name='password_reset_complete'
    ),

]