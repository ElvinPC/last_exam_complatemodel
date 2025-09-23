from django.contrib import admin

from configapp.models.usermodel import *
from configapp.models.studentmodel import *
from configapp.models.teachermodel import *
from configapp.models.groupmodel import Day, Rooms, TableType, Table, GroupStudent

admin.site.register([Teacher,User,Student,Departments,Course,Day,Rooms,TableType,Table,GroupStudent])