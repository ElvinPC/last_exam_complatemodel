from rest_framework.routers import DefaultRouter

from configapp.views import *
from django.urls import path, include
from configapp.views.registerview import *
from configapp.views.groupview import *
from .views import update_user_password

router = DefaultRouter()
# router.register(r'teachers',TeacherCreateApi)
# router.register(r'department',DepartmentAPI)
# router.register(r'course',CourseAPI)


urlpatterns = [
    path('', include(router.urls)),
    path('send_mail/', SendSmsAPIView.as_view(), name='send_email'),
    path('send_sms/', SendSmsAPIView.as_view()),
    path('verify/', VerifyCodeApiView.as_view()),
    path('register/', RegisterApi.as_view()),
    path('days/', DayAPIView.as_view()),
    path('days/<int:pk>/', DayAPIView.as_view()),
    path('rooms/', RoomsAPIView.as_view()),
    path('rooms/<int:pk>/', RoomsAPIView.as_view()),
    path('tabletypes/', TableTypeAPIView.as_view()),
    path('tabletypes/<int:pk>/', TableTypeAPIView.as_view()),
    path('tables/', TableAPIView.as_view()),
    path('tables/<int:pk>/', TableAPIView.as_view()),
    path('groupstudents/', GroupStudentAPIView.as_view()),
    path('groupstudents/<int:pk>/', GroupStudentAPIView.as_view()),
    path('teacher/', TeacherApi.as_view()),
    path('teacher/<int:pk>/', TeacherApi.as_view()),
    path('users/', UserApi.as_view()),
    path('users/<int:pk>/', UserApi.as_view()),
    path('departments/', DepartmentsAPIView.as_view()),
    path('courses/', CourseAPIView.as_view()),
    path('courses/<int:pk>/', CourseAPIView.as_view()),
    path('departments/<int:pk>/', DepartmentsAPIView.as_view()),
    path('update-password/', update_user_password, name='update-password'),
    path('students/', StudentApi.as_view()),
    path('students/<int:pk>/', StudentApi.as_view()),
    path('login/', LoginView.as_view()),
]
