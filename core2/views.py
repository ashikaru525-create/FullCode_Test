import os
import requests
from rest_framework.generics import ListAPIView, CreateAPIView
from dotenv import load_dotenv
from .models import Bid2, Courses, Student, News2, JobRequest, Contact, Worker, Certificate
from .serializers import (
    Bid2Serializer, CoursesSerializer, WorkerSerializer,CertificateSerializer,
    StudentSerializer, News2Serializer, JobRequestSerializer, ContactSerializer
)

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    response = requests.post(url, data=payload)
    print("--- Telegram Debug ---")
    print(f"Status Code: {response.status_code}")
    print(f"Response Text: {response.text}")
    print("----------------------")


#             POST             #
class Bid2CreateAPI(CreateAPIView):
    queryset = Bid2.objects.all()
    serializer_class = Bid2Serializer

    def perform_create(self, serializer):
        instance = serializer.save()
        message_text = (
            "✉️ <b>НОВАЯ ЗАЯВКА</b>\n\n"
            f"<b>Имя:</b> {instance.first_name} {instance.last_name}\n"
            f"<b>Телефон:</b> {instance.numbers}\n"
            f"<b>Описание:</b> {instance.description}\n"
            f"<b>Отправил:</b> {'Да' if instance.is_paid else 'Нет'}"
        )
        send_telegram_message(message_text)


class JobRequestCreateAPI(CreateAPIView):
    queryset = JobRequest.objects.all()
    serializer_class = JobRequestSerializer

    def perform_create(self, serializer):
        instance = serializer.save()

        text = (
            "🆕 <b>Заявка на работу</b>\n\n"
            f"<b>Кем хочет работать:</b> {instance.Human}\n"
            f"<b>Телефон:</b> {instance.number}\n"
            f"<b>Email:</b> {instance.email}\n"
            f"<b>Опыт работы:</b> {'Есть' if instance.test else 'Нет'}\n"
            f"<b>Желаемая зарплата:</b> {instance.money}\n"
            f"<b>Интересует:</b> {instance.interest}"
        )

        send_telegram_message(text)


#           GET данные         #
class CoursesListAPI(ListAPIView):
    queryset = Courses.objects.all()
    serializer_class = CoursesSerializer

class News2ListAPI(ListAPIView):
    queryset = News2.objects.all()
    serializer_class = News2Serializer

class StudentListAPI(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class ContactsListAPI(ListAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class WorkerCreateAPI(CreateAPIView):
    queryset = Worker.objects.all()
    serializer_class = WorkerSerializer


class CertificateCreateAPI(CreateAPIView):
    queryset = Certificate.objects.all()
    serializer_class = CertificateSerializer


