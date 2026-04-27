from django.db import models


class Task(models.Model):
  STATUS_CHOICES = [
    ("pending", "В ожидании"), 
    ("in_progress", "В работе"), 
    ("completed", "Завершено")
  ]
  PRIORITY_CHOICES = [
    ("low", "Низкий"), 
    ("medium", "Средний"), 
    ("high", "Высокий")
  ]

  title = models.CharField(max_length=200, blank=False, null=False)
  description = models.TextField(default="")
  status = models.CharField(choices=STATUS_CHOICES, default="pending")
  priority = models.CharField(choices=PRIORITY_CHOICES, default="medium")
  due_date = models.DateField(blank=True, null=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.title
