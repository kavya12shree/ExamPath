
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import (
    authenticate,
    login as auth_login,
    logout as auth_logout
)
from django.contrib.auth.decorators import login_required
from .models import StudyPlan, MockTest, Question, TestResult


def home(request):
    return render(request, 'accounts/home.html')


def register(request):
    error = ""

    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        email = request.POST.get("email", "").strip()
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        if not full_name or not email or not username or not password:
            error = "Please fill in all fields."

        elif password != confirm_password:
            error = "Passwords do not match."

        elif User.objects.filter(username=username).exists():
            error = "Username already exists."

        elif User.objects.filter(email=email).exists():
            error = "Email already registered."

        else:
            name_parts = full_name.split(maxsplit=1)

            User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=name_parts[0],
                last_name=name_parts[1] if len(name_parts) > 1 else ""
            )

            return render(request, 'accounts/register.html', {
                'success': 'Registration successful! You can now log in.'
            })

    return render(request, 'accounts/register.html', {
        'error': error
    })


def user_login(request):
    error = ""

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')

        else:
            error = "Invalid username or password."

    return render(request, 'accounts/login.html', {
        'error': error
    })


@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')


@login_required
def profile(request):
    return render(request, 'accounts/profile.html')


@login_required
def exam_information(request):
    return render(request, 'accounts/exam_information.html')


@login_required
def exam_guidance(request):
    recommended_exams = []

    if request.method == "POST":
        qualification = request.POST.get("qualification")
        interest = request.POST.get("interest")
        career_goal = request.POST.get("career_goal")

        exam_data = [
            {
                "name": "UPSC Civil Services",
                "qualification": ["Graduate", "Postgraduate"],
                "interests": ["Administration", "Government"],
                "description": "For civil services and administrative careers."
            },
            {
                "name": "SSC CHSL",
                "qualification": ["12th"],
                "interests": ["Government"],
                "description": "For various central government posts."
            },
            {
                "name": "SSC CGL",
                "qualification": ["Graduate", "Postgraduate"],
                "interests": ["Government"],
                "description": "For graduate-level central government jobs."
            },
            {
                "name": "IBPS PO",
                "qualification": ["Graduate", "Postgraduate"],
                "interests": ["Banking"],
                "description": "For Probationary Officer positions in banks."
            },
            {
                "name": "SBI PO",
                "qualification": ["Graduate", "Postgraduate"],
                "interests": ["Banking"],
                "description": "For Probationary Officer positions in SBI."
            },
            {
                "name": "RRB NTPC",
                "qualification": ["12th", "Graduate", "Postgraduate"],
                "interests": ["Railway", "Government"],
                "description": "For eligible railway recruitment posts."
            },
            {
                "name": "GATE",
                "qualification": ["Graduate", "Postgraduate"],
                "interests": ["Engineering"],
                "description": "For eligible engineering graduates and postgraduate opportunities."
            },
            {
                "name": "SSC JE",
                "qualification": ["Diploma", "Graduate", "Postgraduate"],
                "interests": ["Engineering"],
                "description": "For eligible engineering diploma and degree holders."
            },
            {
                "name": "RRB JE",
                "qualification": ["Diploma", "Graduate", "Postgraduate"],
                "interests": ["Engineering", "Railway"],
                "description": "For eligible engineering diploma and degree holders."
            }
        ]

        for exam in exam_data:
            if (
                qualification in exam["qualification"]
                and (
                    interest in exam["interests"]
                    or career_goal in ["Officer", "General"]
                )
            ):
                recommended_exams.append(exam)

    return render(request, 'accounts/exam_guidance.html', {
        'recommended_exams': recommended_exams,
        'submitted': request.method == "POST"
    })


@login_required
def study_planner(request):
    if request.method == "POST":
        StudyPlan.objects.create(
            user=request.user,
            study_date=request.POST.get("study_date"),
            subject=request.POST.get("subject"),
            topic=request.POST.get("topic"),
            start_time=request.POST.get("start_time"),
            end_time=request.POST.get("end_time"),
            notes=request.POST.get("notes", "")
        )

        return redirect('study_planner')

    plans = StudyPlan.objects.filter(
        user=request.user
    ).order_by('study_date')

    return render(request, 'accounts/study_planner.html', {
        'plans': plans
    })


@login_required
def mock_tests(request):
    categories = MockTest.CATEGORY_CHOICES

    selected_category = request.GET.get('category', '')

    tests = MockTest.objects.all()

    if selected_category:
        tests = tests.filter(category=selected_category)

    return render(request, 'accounts/mock_tests.html', {
        'categories': categories,
        'selected_category': selected_category,
        'tests': tests
    })


@login_required
def take_test(request, test_id):
    test = get_object_or_404(MockTest, id=test_id)
    questions = test.questions.all()

    if request.method == "POST":
        score = 0

        for question in questions:
            answer = request.POST.get(f'question_{question.id}')

            if answer == question.correct_answer:
                score += 1

        result = TestResult.objects.create(
            user=request.user,
            test=test,
            score=score,
            total_questions=questions.count()
        )

        return render(request, 'accounts/test_result.html', {
            'score': score,
            'total_questions': questions.count(),
            'test': test,
            'result': result
        })

    return render(request, 'accounts/take_test.html', {
        'test': test,
        'questions': questions
    })


def user_logout(request):
    auth_logout(request)
    return redirect('home')












