from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator



class student_model(models.Model):
    S_School=models.CharField(max_length=100,unique=True,default=True,null=True)
    S_Name=models.CharField(max_length=100,unique=True,default=True,null=True)
    S_Class=models.IntegerField()
    S_Age=models.IntegerField(validators=[MinValueValidator(10),MaxValueValidator(20)])
    S_Place=models.TextField(max_length=100)
    S_Marks=models.FloatField()
    S_Image=models.ImageField(upload_to='image/')

