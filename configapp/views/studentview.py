from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema

from configapp.models import User
from configapp.models.studentmodel import Student
from configapp.permission import AdminOnlyPermission
from configapp.serializers.studentserializers import StudentChangePasswordSerializer, \
    WaddStudentSerializers
from django.core.cache import cache
from django.shortcuts import get_object_or_404


class StudentApi(APIView):
    permission_classes = [AdminOnlyPermission]

    @swagger_auto_schema(request_body=WaddStudentSerializers)
    def post(self, request):
        serializer = WaddStudentSerializers(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({"message": "Student qoshildi!"}, status=status.HTTP_201_CREATED)

    def get(self, request, pk=None):
        if pk:
            student = get_object_or_404(Student, pk=pk)
            serializer = WaddStudentSerializers(student)
            return Response(serializer.data, status=status.HTTP_200_OK)
        students = Student.objects.all()
        serializer = WaddStudentSerializers(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(request_body=WaddStudentSerializers)
    def put(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        serializer = WaddStudentSerializers(student, data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        student.delete()
        return Response({"detail": "Ochirildi"}, status=status.HTTP_204_NO_CONTENT)


from django.core.cache import cache


class StudentChangePassword(APIView):
    @swagger_auto_schema(request_body=StudentChangePasswordSerializer)
    def post(self, request):
        serializer = StudentChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]
        otp_code = serializer.validated_data["otp_code"]

        cached_code = cache.get(f"sms_{email}")
        if cached_code is None or cached_code != otp_code:
            return Response(
                data={"message": "OTP kod noto‘g‘ri yoki muddati tugagan"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.filter(email=email).first()
        if not user:
            return Response(data={"message": "User topilmadi"}, status=status.HTTP_404_NOT_FOUND)

        if not user.check_password(serializer.validated_data["old_password"]):
            return Response(data={"message": "Eski parol noto'g'ri"}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(serializer.validated_data["new_password"])
        user.is_active = True
        user.save()

        cache.delete(f"sms_{email}")

        return Response(data={"message": "Parol muvaffaqiyatli o'zgartirildi va akkaunt faollashdi"},
                        status=status.HTTP_200_OK)
