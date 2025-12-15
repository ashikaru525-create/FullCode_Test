from django.urls import path
from core2.views import (
    Bid2CreateAPI,StudentListAPI,
    CoursesListAPI,News2ListAPI,
    JobRequestCreateAPI,WorkerCreateAPI,
    CreateAPIView
)

urlpatterns = [
    # --- POST-маршруты для создания заявок ---
    path('bid2/', Bid2CreateAPI.as_view(), name='bid2-create'),
    path('job/', JobRequestCreateAPI.as_view(), name='job-create'),
    # --- GET-маршруты для получения данных ---
    path('certificate', CreateAPIView.as_view(), name='certif-list'),
    path('work/', WorkerCreateAPI.as_view(), name='worker-list'),
    path('courses/', CoursesListAPI.as_view(), name='courses-list'),
    path('student/', StudentListAPI.as_view(), name='student-list'),
    path('about/', News2ListAPI.as_view(), name='news2-list'),
]