from django.db.models import Count, Sum, Q
from django.utils import timezone
from rest_framework import generics, permissions
from django.conf import settings
from .models import Course, Student, Lesson, Payment, Attendance
from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response

from .serializers import (
    CourseSerializer,
    StudentSerializer,
    LessonSerializer,
    PaymentSerializer,
    AttendanceSerializer
)
import requests

class TeacherSearchAPI(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        query = request.query_params.get('search', '')
        teachers = User.objects.filter(
            Q(username__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )[:10]

        data = [
            {
                'id': t.id,
                'name': f"{t.first_name} {t.last_name}" if t.first_name else t.username
            } for t in teachers
        ]

        return Response(data)


class CourseCreateAPI(generics.CreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        course = serializer.save()

        requests.post(
            f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage",
            json={
                "chat_id": settings.TELEGRAM_CHAT_ID,
                "text": (
                    "📘 НОВЫЙ КУРС\n\n"
                    f"Название: {course.title}\n"
                    f"Цена: {course.price}\n"
                    f"Уровень: {course.get_level_display()}"
                )
            }
        )


class ReportsAPI(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()

        # Простой пример отчёта
        monthly_payments = Payment.objects.filter(
            is_confirmed=True,
            payment_date__year=today.year
        ).values('payment_date__month').annotate(
            total=Sum('amount'),
            count=Count('id')
        ).order_by('payment_date__month')

        data = list(monthly_payments)
        return Response(data)



class StudentCreateAPI(generics.CreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        student = serializer.save()

        requests.post(
            f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage",
            json={
                "chat_id": settings.TELEGRAM_CHAT_ID,
                "text": (
                    "👨‍🎓 НОВЫЙ СТУДЕНТ\n\n"
                    f"Имя: {student.first_name} {student.last_name}\n"
                    f"Email: {student.email}\n"
                    f"Телефон: {student.phone}"
                )
            }
        )


class LessonCreateAPI(generics.CreateAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        lesson = serializer.save()

        requests.post(
            f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage",
            json={
                "chat_id": settings.TELEGRAM_CHAT_ID,
                "text": (
                    "📚 НОВЫЙ УРОК\n\n"
                    f"Название: {lesson.title}\n"
                    f"Курс: {lesson.course.title}\n"
                    f"Дата: {lesson.date_time}"
                )
            }
        )


class PaymentCreateAPI(generics.CreateAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        payment = serializer.save()

        requests.post(
            f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage",
            json={
                "chat_id": settings.TELEGRAM_CHAT_ID,
                "text": (
                    "💰 НОВЫЙ ПЛАТЕЖ\n\n"
                    f"Студент: {payment.student.first_name} {payment.student.last_name}\n"
                    f"Курс: {payment.course.title}\n"
                    f"Сумма: {payment.amount}\n"
                    f"Метод: {payment.payment_method}"
                )
            }
        )


class AttendanceCreateAPI(generics.CreateAPIView):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        attendance = serializer.save()

        requests.post(
            f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage",
            json={
                "chat_id": settings.TELEGRAM_CHAT_ID,
                "text": (
                    "🟢 ПОСЕЩАЕМОСТЬ\n\n"
                    f"Студент: {attendance.student.first_name}\n"
                    f"Урок: {attendance.lesson.title}\n"
                    f"Статус: {attendance.get_status_display()}"
                )
            }
        )


class DashboardStatsAPI(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()

        data = {
            "students_total": Student.objects.count(),
            "students_active": Student.objects.filter(status="active").count(),
            "courses_total": Course.objects.count(),
            "courses_active": Course.objects.filter(is_active=True).count(),
            "total_income": float(
                Payment.objects.filter(is_confirmed=True)
                .aggregate(total=Sum("amount"))["total"] or 0
            ),
            "students_this_month": Student.objects.filter(
                created_at__year=today.year,
                created_at__month=today.month
            ).count(),
            "pending_payments": Payment.objects.filter(is_confirmed=False).count()
        }

        return Response(data)



class UserListAPI(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        users = User.objects.all()[:50]
        data = [
            {
                'id': u.id,
                'username': u.username,
                'full_name': f"{u.first_name} {u.last_name}" if u.first_name else u.username,
                'email': u.email
            }
            for u in users
        ]
        return Response(data)
