from django.db import models
from accounts.models import CustomUser
from django.conf import settings

class Quiz(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    teacher = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'TEACHER'}
    )

    duration = models.IntegerField(help_text="Duration in minutes")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Question(models.Model):

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    text = models.TextField()

    def __str__(self):
        return self.text


class Option(models.Model):

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="options"
    )

    text = models.CharField(max_length=200)

    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text


class Attempt(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'STUDENT'},
        related_name="quiz_attempts"
    )

    quiz = models.ForeignKey(
        'exams.Quiz',
        on_delete=models.CASCADE,
        related_name="attempts"
    )

    score = models.PositiveIntegerField(default=0)
    total = models.PositiveIntegerField(default=0)
    percentage = models.FloatField(default=0.0)

    attempted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'quiz')  # 🔒 Anti multiple attempts
        ordering = ['-attempted_at']

class Answer(models.Model):

    attempt = models.ForeignKey('Attempt', on_delete=models.CASCADE)

    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    selected_option = models.ForeignKey(Option, on_delete=models.CASCADE)

    def __str__(self):
        return self.question.text
    
    