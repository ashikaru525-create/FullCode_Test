from rest_framework import serializers
from .models import Bid2, Courses, Student, News2, JobRequest, Contact, Worker, Certificate

class Bid2Serializer(serializers.ModelSerializer):
    class Meta:
        model = Bid2
        fields = "__all__"

class CoursesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Courses
        fields = "__all__"

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
        ref_name = 'Core2StudentSerializer'  # уникальное имя для Swagger



class News2Serializer(serializers.ModelSerializer):
    class Meta:
        model = News2
        fields = "__all__"


class JobRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobRequest
        fields = ['number', 'email', 'Human', 'test', 'money', 'interest']


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = "__all__"


class WorkerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Worker
        fields = "__all__"


class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = "__all__"



