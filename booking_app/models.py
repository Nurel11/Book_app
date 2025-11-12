from symtable import Class
from xml.dom.domreg import registered

from PIL.Image import register_decoder
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class Country(models.Model):
    country_image = models.ImageField(upload_to='country_img'  )
    country_name = models.CharField(max_length=30, unique=True)

    def __str__ (self):
        return self.country_name

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                       MaxValueValidator(80)],
                                           null=True, blank= True)
user_image = models.ImageField(upload_to='users_photo', null=True, blank=True)
country = models.ForeignKey(County, on_delete=models.CASCADE, null=True, blank=True)
phone_number = PhoneNumberField(null=True, blank=True)
registered_date = models.DateField(auto_now_add=True)
RoleChoices = (
('client', 'client'),
('owner', 'owner')
)
user_role = models.CharField(max_length=20, choices=RoleChoices, default='client')

def __str__(self):
    return f'{self.first_name}, {self.last_name}'

class Hotel(models.Model):
    hotel_name = models.CharField(max_length=50)
    country models