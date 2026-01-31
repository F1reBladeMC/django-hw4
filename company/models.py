from django.db import models

# Create your models here.

class CompanyInfo(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название компании")
    about = models.TextField(verbose_name="Краткое описание компании")
    logo = models.ImageField(upload_to='logos/', verbose_name="Логотип компании", blank=True, null=True)
    address = models.CharField(max_length=300, verbose_name="Адрес компании")
    email = models.EmailField(verbose_name="Контактный email")
    phone = models.CharField(max_length=20, verbose_name="Номер телефона")
    working_hours = models.CharField(max_length=100, verbose_name="Время работы")
    
    class Meta:
        verbose_name = "Информация о компании"
        verbose_name_plural = "Информация о компаниях"
    
    def __str__(self):
        return self.name
