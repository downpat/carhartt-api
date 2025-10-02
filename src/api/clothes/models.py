from django.db import models
from django.contrib.auth.models import User


class AuditEntry(models.Model):
    create_timestamp = models.DateTimeField(auto_now_add=True)
    create_user = models.ForeignKey(
        User,
        null=True,
        on_delete=models.SET_NULL,
        related_name='created_entries'
    )
    update_timestamp = models.DateTimeField(auto_now=True)
    update_user = models.ForeignKey(
        User,
        null=True,
        on_delete=models.SET_NULL,
        related_name='updated_entries'
    )

GARMENT_PURPOSE_CHOICES = [
    ('w', 'Work'),
    ('c', 'Casual'),
    ('a', 'Active'),
]
class Garment(AuditEntry):
    material = models.CharField(choices=GARMENT_PURPOSE_CHOICES)
    purpose = models.CharField(max_length=3)

class Pants(models.Model):
    waist = models.IntegerField()
    length = models.IntegerField()
    garment = models.OneToOneField(
        Garment,
        null=True,
        on_delete=models.SET_NULL
    )

SHIRT_SIZE_CHOICES = [
    ('2xs', 'Xtra Xtra Small'),
    ('xs', 'Xtra Small'),
    ('s', 'Small'),
    ('m', 'Medium'),
    ('l', 'Large'),
    ('xl', 'Xtra Large'),
    ('2xl', 'Xtra Xtra Large'),
    ('3xl', 'Huge'),
    ('4xl', 'Big Ol Boy'),
]
class Shirt(models.Model):
    size = models.CharField(max_length=3, choices=SHIRT_SIZE_CHOICES)
    garment = models.ForeignKey(
        Garment,
        null=True,
        on_delete=models.SET_NULL
    )

HAT_FRACTION_CHOICES = [
    ('1/8', '1/8'),
    ('1/4', '1/4'),
    ('3/8', '3/8'),
    ('1/2', '1/2'),
    ('5/8', '5/8'),
    ('3/4', '3/4'),
    ('7/8', '7/8'),
]
class Hat(Garment):
    full_size = models.IntegerField()
    fraction_size = models.CharField(max_length=3, choices=HAT_FRACTION_CHOICES)

