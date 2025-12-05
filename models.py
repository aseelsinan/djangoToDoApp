from django.db import models
from django.contrib.auth.models import User
class TODO(models.Model):
    task_id=models.AutoField(primary_key=True,auto_created=True)
    task_tittle=models.CharField(max_length=50)
    task_date=models.DateTimeField(auto_now_add=True)
    task_user =models.ForeignKey(User, on_delete=models.CASCADE)