from django.db import models

class EnergyAsset(models.Model):

    ASSET_TYPES = [
        ('SOLAR', 'Solar'),
        ('WIND', 'Wind'),
    ]

    name = models.CharField(max_length=200)
    asset_type = models.CharField(max_length=20, choices=ASSET_TYPES)
    location = models.CharField(max_length=200)
    capacity_mw = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name