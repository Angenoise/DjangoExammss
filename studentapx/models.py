from django.db import models
from django.utils import timezone

class StudentRecord(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    year_level = models.IntegerField()
    date_registered = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.full_name} ({self.student_id})"
