from django.contrib import admin
from .models import Quiz, Question, Option, Attempt

# Register your models here.

admin.site.register(Quiz)

admin.site.register(Question)

admin.site.register(Option)

admin.site.register(Attempt)