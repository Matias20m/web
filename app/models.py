from django.db import models

class Modelo_1(models.Model):
    fullname = models.CharField(max_length=100)
    language = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.fullname
