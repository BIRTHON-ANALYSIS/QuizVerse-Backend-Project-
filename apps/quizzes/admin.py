from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import Category, Quiz


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "difficulty",
        "passing_score",
        "is_active",
    )

    list_filter = (
        "category",
        "difficulty",
        "is_active",
    )

    search_fields = ("title",)









from .models import (
    Category,
    Quiz,
    Question,
    Choice,
    QuizQuestion,
    QuizAttempt,
    UserAnswer,
)

admin.site.register(Question)
admin.site.register(Choice)
admin.site.register(QuizQuestion)
admin.site.register(QuizAttempt)
admin.site.register(UserAnswer)