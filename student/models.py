from django.db import models
class student(models.Model):
    sid = models.CharField(max_length=20)
    sname = models.CharField(max_length=100)
    semail = models.EmailField()
    scontact = models.CharField(max_length=15)
    class Meta:
        db_table = "student"