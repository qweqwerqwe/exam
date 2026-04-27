from django.shortcuts import render
from todo.models import Task
from todo.serializer import TaskSerializer
from rest_framework import viewsets


class TaskViewSet(viewsets.ModelViewSet):
  queryset = Task.objects.all().order_by('-created_at')
  serializer_class = TaskSerializer