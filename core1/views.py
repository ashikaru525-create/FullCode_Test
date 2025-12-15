from rest_framework.generics import ListAPIView, CreateAPIView
from .models import Bid, Services, Project, Founder, Team, Logo, News
from dotenv import load_dotenv
from .serializers import (
    BidSerializer, ServicesSerializer, ProjectSerializer,
    FounderSerializer, TeamSerializer, LogoSerializer, NewsSerializer
)
import os
import requests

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


class BidCreateAPI(CreateAPIView):
    queryset = Bid.objects.all()
    serializer_class = BidSerializer

    def perform_create(self, serializer):
        instance = serializer.save()

        message_text = (
            "✉️ <b>НОВАЯ ЗАЯВКА</b>\n\n"
            f"<b>Имя:</b> {instance.first_name} {instance.last_name}\n"
            f"<b>Телефон:</b> {instance.numbers}\n"
            f"<b>Отправил:</b> {'Да' if instance.is_paid else 'Нет'}"
        )

        send_telegram_message(message_text)

class LogoListAPI(ListAPIView):
    queryset = Logo.objects.all()
    serializer_class = LogoSerializer

class ServicesListAPI(ListAPIView):
    queryset = Services.objects.all()
    serializer_class = ServicesSerializer

class ProjectListAPI(ListAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer

class FounderListAPI(ListAPIView):
    queryset = Founder.objects.all()
    serializer_class = FounderSerializer

class TeamListAPI(ListAPIView):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer

class NewsListAPI(ListAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer


