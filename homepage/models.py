from django.db import models

class UserInput(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=100)
    mode = models.CharField(max_length=10)  # online/offline

    def _str_(self):
        return self.name