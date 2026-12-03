from django.db import models
from django.conf import settings

class Listing(models.Model):
    class Condition(models.TextChoices):
        LIKE_NEW="like_new","Like new"
        GOOD = "good", "Good"
        FAIR = "fair", "Fair"
        DAMAGED = "damaged","Damaged"
        

    class Status(models.TextChoices):
        ACTIVE = "active","Active"
        SOLD = "sold","Sold"

    status= models.CharField(max_length=20, choices=Status.choices, default= Status.ACTIVE)


    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="listings")
    brand = models.CharField(max_length=50)
    model_name = models.CharField(max_length=100)
    storage_gb=models.PositiveIntegerField()
    ram_gb=models.PositiveIntegerField()
    condition = models.CharField(max_length=20, choices=Condition.choices)
    battery_health = models.PositiveSmallIntegerField()
    price = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    location = models.CharField (max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} {self.model_name}-Rs {self.price}"
    