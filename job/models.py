from django.db import models

# Create your models here.
class Company(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    name = models.CharField(max_length=200, null=True, blank=True)
    position = models.CharField(max_length=200, null=True, blank=True)
    description = models.CharField(max_length=2000, blank=True, null=True)
    salary = models.IntegerField(null=True)
    experience = models.IntegerField(null=True)
    location = models.CharField(max_length=200, null=True, blank=True)
    
    def __str__(self):
        return self.name
    


class Candidates(models.Model):
    category = (
        ('Male','male'),
        ('Female','female'),
        ('Other','other'),
    )

    name = models.CharField(max_length=200,null=True)
    dob = models.DateField(null=True)
    gender= models.CharField(max_length=200,null=True,choices =category)
    mobile = models.CharField(max_length=200,null=True)
    email = models.CharField(max_length=200,null=True)
    resume = models.FileField(null=True)
    company = models.ManyToManyField(Company,blank=True)

    def __str__(self):
        return self.name