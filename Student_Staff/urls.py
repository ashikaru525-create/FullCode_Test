from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('dashboard/stats/', views.DashboardStatsAPI.as_view(), name='dashboard-stats'),

    # Курсы
    path('courses/', views.CourseCreateAPI.as_view(), name='course-create'),

    # Студенты
    path('students/<int:pk>/', views.StudentCreateAPI.as_view(), name='student-detail'),

    # Уроки
    path('lessons/', views.LessonCreateAPI.as_view(), name='lesson-create'),

    # Платежи
    path('payments/', views.PaymentCreateAPI.as_view(), name='payment-create'),

    # Посещаемость
    path('attendance/', views.AttendanceCreateAPI.as_view(), name='attendance-create'),

    # Отчеты
    path('reports/', views.ReportsAPI.as_view(), name='reports'),

    # Преподаватели и пользователи
    path('teachers/search/', views.TeacherSearchAPI.as_view(), name='teacher-search'),
    path('users/', views.UserListAPI.as_view(), name='user-list'),
]
