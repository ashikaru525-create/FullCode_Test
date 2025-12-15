from django.contrib import admin
from .models import Course, Student, Lesson, Payment, Attendance


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'level', 'price', 'duration_months', 'is_active', 'teacher', 'created_at')
    list_filter = ('level', 'is_active', 'created_at')
    search_fields = ('title', 'teacher__username')
    readonly_fields = ('created_at',)
    list_editable = ('is_active', 'price')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone', 'course', 'status', 'payment_status', 'start_date')
    list_filter = ('status', 'payment_status', 'course', 'start_date')
    search_fields = ('first_name', 'last_name', 'email', 'phone')
    readonly_fields = ('created_at',)
    list_editable = ('status', 'payment_status')


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'date_time', 'duration_minutes', 'is_completed')
    list_filter = ('course', 'is_completed', 'date_time')
    search_fields = ('title', 'course__title')
    list_editable = ('is_completed',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'amount', 'payment_date', 'payment_method', 'is_confirmed')
    list_filter = ('is_confirmed', 'payment_date', 'payment_method')
    search_fields = ('student__first_name', 'student__last_name', 'course__title')
    list_editable = ('is_confirmed',)


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'lesson', 'status', 'notes')
    list_filter = ('status', 'lesson')
    search_fields = ('student__first_name', 'student__last_name', 'lesson__title')
