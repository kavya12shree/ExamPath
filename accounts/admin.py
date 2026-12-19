
from django.contrib import admin
from .models import StudyPlan, MockTest, Question, TestResult


@admin.register(StudyPlan)
class StudyPlanAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject', 'topic', 'study_date')


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


@admin.register(MockTest)
class MockTestAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'subject', 'duration_minutes')
    list_filter = ('category', 'subject')
    search_fields = ('title', 'subject')
    inlines = [QuestionInline]


@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'test', 'score', 'total_questions', 'attempted_at')
    list_filter = ('test', 'attempted_at')

