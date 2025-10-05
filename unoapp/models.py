from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
class club(models.Model):
    CLUB_CHOICE=[
        ('RMA','Real Madrid'),
        ('LIV','Liverpool'),
        ('FCB','F.C Barcelona'),
        ('MUN','Manchester United'),
                 ]
    name=models.CharField(max_length=77)
    
    #For Images 
    image=models.ImageField(upload_to='pics/')
    date_added=models.DateTimeField(default=timezone.now)
    type=models.CharField(max_length=3,choices=CLUB_CHOICE)
    description=models.TextField(default="")
    
    
    def __str__(self):
        return self.name
    
    
    
    
    #one to many relations
    
    
class clubReview(models.Model):
    club=models.ForeignKey(club,on_delete=models.CASCADE , related_name='review')
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    rating=models.IntegerField()
    comment=models.TextField()
    date_added=models.DateTimeField(default=timezone.now)
    
    
    def __str__(self):
        return f'{self.user.username}  review for {self.club.name}'
     
     
     
     
     
     
  ##Many to Many Relations 
  
class store(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    team_varities=models.ManyToManyField(club , related_name='stores')
    
    
    def __str__(self):
        return self.name




###One to One relationshops

class TeamCretificate (models.Model):
    club=models.OneToOneField(club,on_delete=models.CASCADE , related_name='certificate')
    certificate_number=models.CharField(max_length=100)
    issued_date=models.DateTimeField(default=timezone.now)
    valid_date=models.DateTimeField()   
    
    
    def __str__(self):
       return f'Certificate for {self.name.club}'