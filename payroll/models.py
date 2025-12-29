from django.db import models
from accounts.models import User

class Payroll(models.Model):
    employee = models.ForeignKey(User, on_delete=models.CASCADE)
    basic_salary = models.FloatField()
    hra = models.FloatField()
    deductions = models.FloatField()
    net_salary = models.FloatField()
    month = models.CharField(max_length=20)
