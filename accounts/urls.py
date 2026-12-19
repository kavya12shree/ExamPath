
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('exams/', views.exam_information, name='exam_information'),
    path('guidance/', views.exam_guidance, name='exam_guidance'),
    path('study-planner/', views.study_planner, name='study_planner'),
    path('mock-tests/', views.mock_tests, name='mock_tests'),
    path('mock-tests/<int:test_id>/', views.take_test, name='take_test'),
    path('logout/', views.user_logout, name='logout'),
]






