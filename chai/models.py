from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


# Create your models here.

#this is a schema which tells how data is stored in database or how db will look like
class chaiVariety(models.Model):
    CHAI_TYPE_CHOICE=[
        ('ML','MASALA'),
        ('GR','GINGER'),
        ('KL','KIWI'),
        ('EL','ELAICHI'),
    ]
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='chais/')
    date_added=models.DateTimeField(default=timezone.now)
    type=models.CharField(max_length=2,choices=CHAI_TYPE_CHOICE)
    description=models.TextField(default='')

    def __str__(self):     #used to return string representation of the object
        return self.name
    

#one to many  -one chai at many store
class chaiReview(models.Model):
    chai=models.ForeignKey(chaiVariety, on_delete=models.CASCADE, related_name='reviews')
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    rating=models.IntegerField()
    comment=models.TextField()
    date_added=models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.user.username} review for {self.chai.name}'

#many to many--one chai at many store ,may chai at one store;
class store(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField()
    chai_varieties=models.ManyToManyField(chaiVariety,related_name='stores')

    def __str__(self):
        return self.name
    
#one to one --chai cirtificate

class chaiCertificate(models.Model):
    chai=models.OneToOneField(chaiVariety, on_delete=models.CASCADE, related_name='certificate')
    certificate_number=models.CharField()
    issued_date=models.DateTimeField(default=timezone.now)
    valid_until=models.DateTimeField()

    def __str__(self):
        return f'certificate for {self.chai.name}'






