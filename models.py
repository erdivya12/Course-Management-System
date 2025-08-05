from django.db import models

class register(models.Model):
    srno=models.AutoField(primary_key=True)
    fnm=models.CharField(max_length=40)
    dob=models.DateField()
    gender=models.CharField(max_length=10)
    address=models.CharField(max_length=100)
    mno=models.BigIntegerField()
    emailid=models.CharField(max_length=45)
    pwd=models.CharField(max_length=15)
    role=models.CharField(max_length=15)