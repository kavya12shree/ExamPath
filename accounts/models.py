

from django.db import models
from django.contrib.auth.models import User


class StudyPlan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    study_date = models.DateField()
    subject = models.CharField(max_length=100)
    topic = models.CharField(max_length=200)
    start_time = models.TimeField()
    end_time = models.TimeField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.subject


class MockTest(models.Model):

    CATEGORY_CHOICES = [
        ('government', 'Government Exams'),
        ('engineering', 'Engineering Exams'),
        ('computer_science', 'Computer Science Subjects'),
    ]

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default='computer_science'
    )

    subject = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    duration_minutes = models.PositiveIntegerField(default=20)

    def __str__(self):
        return self.title


class Question(models.Model):
    test = models.ForeignKey(
        MockTest,
        on_delete=models.CASCADE,
        related_name='questions'
    )

    question_text = models.TextField()
    option_a = models.CharField(max_length=300)
    option_b = models.CharField(max_length=300)
    option_c = models.CharField(max_length=300)
    option_d = models.CharField(max_length=300)

    correct_answer = models.CharField(
        max_length=1,
        choices=[
            ('A', 'Option A'),
            ('B', 'Option B'),
            ('C', 'Option C'),
            ('D', 'Option D')
        ]
    )

    explanation = models.TextField(blank=True)

    def __str__(self):
        return self.question_text


class TestResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    test = models.ForeignKey(MockTest, on_delete=models.CASCADE)
    score = models.IntegerField()
    total_questions = models.IntegerField()
    attempted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.test.title}"
