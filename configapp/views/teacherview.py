from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from django.shortcuts import get_object_or_404
from configapp.models.teachermodel import Teacher, Course, Departments
from configapp.permission import AdminOnlyPermission
from configapp.serializers import CourseSerializer
from configapp.serializers.teacherserializers import TeacherSerializers, DepartmentsSerializer


class TeacherApi(APIView):

    @swagger_auto_schema(request_body=TeacherSerializers)
    def post(self, request):
        serializer = TeacherSerializers(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({"message": "Teacher qoshildi!"}, status=status.HTTP_201_CREATED)

    def get(self, request, pk=None):
        if pk:
            teacher = get_object_or_404(Teacher, pk=pk)
            serializer = TeacherSerializers(teacher)
            return Response(serializer.data, status=status.HTTP_200_OK)
        teachers = Teacher.objects.all()
        serializer = TeacherSerializers(teachers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(request_body=TeacherSerializers)
    def put(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk)
        serializer = TeacherSerializers(teacher, data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk)
        teacher.delete()
        return Response({"detail": "O'chirildi"}, status=status.HTTP_204_NO_CONTENT)


class CourseAPIView(APIView):
    permission_classes = [AdminOnlyPermission]
    def get(self, request, pk=None):
        if pk:
            try:
                course = Course.objects.get(pk=pk)
            except Course.DoesNotExist:
                return Response({"detail": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
            serializer = CourseSerializer(course)
            return Response(serializer.data)
        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=CourseSerializer)
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @swagger_auto_schema(request_body=CourseSerializer)
    def put(self, request, pk):
        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response({"detail": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseSerializer(course, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response({"detail": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
        course.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class DepartmentsAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            try:
                dept = Departments.objects.get(pk=pk)
            except Departments.DoesNotExist:
                return Response({"detail": "Department not found"}, status=status.HTTP_404_NOT_FOUND)
            serializer = DepartmentsSerializer(dept)
            return Response(serializer.data)
        departments = Departments.objects.all()
        serializer = DepartmentsSerializer(departments, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=DepartmentsSerializer)
    def post(self, request):
        serializer = DepartmentsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @swagger_auto_schema(request_body=DepartmentsSerializer)
    def put(self, request, pk):
        try:
            dept = Departments.objects.get(pk=pk)
        except Departments.DoesNotExist:
            return Response({"detail": "Department not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = DepartmentsSerializer(dept, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        try:
            dept = Departments.objects.get(pk=pk)
        except Departments.DoesNotExist:
            return Response({"detail": "Department not found"}, status=status.HTTP_404_NOT_FOUND)
        dept.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
