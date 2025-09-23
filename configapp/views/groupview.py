from drf_yasg.utils import swagger_auto_schema
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from configapp.models.groupmodel import *
from configapp.serializers.groupserializers import *


# Day CRUD
class DayAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            day = Day.objects.get(pk=pk)
            serializer = DaySerializer(day)
            return Response(serializer.data)
        days = Day.objects.all()
        serializer = DaySerializer(days, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=DaySerializer)
    def post(self, request):
        serializer = DaySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        day = Day.objects.get(pk=pk)
        serializer = DaySerializer(day, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        day = Day.objects.get(pk=pk)
        day.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class RoomsAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            room = Rooms.objects.get(pk=pk)
            serializer = RoomsSerializer(room)
            return Response(serializer.data)
        rooms = Rooms.objects.all()
        serializer = RoomsSerializer(rooms, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=RoomsSerializer)
    def post(self, request):
        serializer = RoomsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        room = Rooms.objects.get(pk=pk)
        serializer = RoomsSerializer(room, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        room = Rooms.objects.get(pk=pk)
        room.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
class TableTypeAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            obj = TableType.objects.get(pk=pk)
            serializer = TableTypeSerializer(obj)
            return Response(serializer.data)
        obj_list = TableType.objects.all()
        serializer = TableTypeSerializer(obj_list, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=TableTypeSerializer)
    def post(self, request):
        serializer = TableTypeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = TableType.objects.get(pk=pk)
        serializer = TableTypeSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        obj = TableType.objects.get(pk=pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
class TableAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            obj = Table.objects.get(pk=pk)
            serializer = TableSerializer(obj)
            return Response(serializer.data)
        obj_list = Table.objects.all()
        serializer = TableSerializer(obj_list, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=TableSerializer)
    def post(self, request):
        serializer = TableSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = Table.objects.get(pk=pk)
        serializer = TableSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        obj = Table.objects.get(pk=pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
class GroupStudentAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            obj = GroupStudent.objects.get(pk=pk)
            serializer = GroupStudentSerializer(obj)
            return Response(serializer.data)
        obj_list = GroupStudent.objects.all()
        serializer = GroupStudentSerializer(obj_list, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=GroupStudentSerializer)
    def post(self, request):
        serializer = GroupStudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = GroupStudent.objects.get(pk=pk)
        serializer = GroupStudentSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        obj = GroupStudent.objects.get(pk=pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)