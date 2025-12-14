from django.db import models

# Модель "Роль"
class Role(models.Model):
    name = models.CharField(max_length=20)
    #name = models.TextField()

# Модель "Користувач"
class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True)
