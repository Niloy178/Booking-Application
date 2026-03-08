from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# Create your models here.



class Room(models.Model):
    
    ROOM_TYPES = [
        ('suite', 'suite'),
        ('standard', 'Standard Room'),
        ('delux', 'Delux Room')
    ]
    
    CURRENCY_TYPES = [
        ('USD', 'USD'),
        ('EUR', 'EUR'),
    ]
    
    name = models.CharField(max_length=100, blank=True, default='')
    type = models.CharField(max_length=100, choices=ROOM_TYPES)
    price_per_night = models.IntegerField(default=150)
    currency = models.CharField(max_length=50, choices=CURRENCY_TYPES)
    max_occupy = models.IntegerField(default=1)
    description = models.TextField(max_length=1000)
    
    def __str__(self):
        return f"{self.name} ({self.type})"
    
class RoomImage(models.Model):
    image = models.ImageField(upload_to='room_images/')
    caption = models.CharField(max_length=255, blank=True, null=True)
    room = models.ForeignKey(Room, related_name='images', on_delete=models.CASCADE)
    
    def __str__(self):
        return f"Image for {self.room.name} - {self.caption or 'No caption'}"
    
class OccupiedDate(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='occupaied_dates')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='booked_dates')
    date = models.DateField()
    
    def __str__(self):
        return f"{self.date} - {self.room.name} booked by {self.user.username}"
    
    
# For creating user

class User(AbstractUser):
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=100, default='')
    