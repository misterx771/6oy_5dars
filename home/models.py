from django.db import models
from django.core.exceptions import ValidationError

class StatusChoices(models.TextChoices):
    SALE = "sale", "Sale"
    RENT = "rent", "Rent"

class CategoryHome(models.Model):
    name = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "CategoryHome"
        verbose_name_plural = "CategoryHome"
    
    def __str__(self):
        return f"{self.name}"
    
    
class Home(models.Model):
    name = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    addres = models.CharField(max_length=150)
    description = models.TextField()
    main_image = models.FileField(upload_to="home/")
    size = models.DecimalField(max_digits=8, decimal_places=2)
    floor = models.PositiveSmallIntegerField(default=1, blank=True, null=True)
    new = models.BooleanField(default=True)
    status = models.CharField(max_length=150, choices=StatusChoices, default=StatusChoices.SALE)
    recomended = models.BooleanField(default=False)
    category = models.ForeignKey(CategoryHome, on_delete=models.CASCADE)
    
    class Meta:
        verbose_name = "Home"
        verbose_name_plural = "Home"
    
    def __str__(self):
        return f"{self.name}"
    
    
class ProductImage(models.Model):
    image = models.FileField(upload_to='home/')
    home = models.ForeignKey(Home, on_delete=models.CASCADE)
    
    def __str__(self):
        return f'{self.home.name} - {self.image.url}'
    
class Client(models.Model):
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=50)
    text = models.TextField()
    title = models.CharField(max_length=150)
    image = models.FileField(upload_to='client/')
    
    class Meta:
        verbose_name = "Client"
        verbose_name_plural = "Client"
    
    def __str__(self):
        return f'{self.name}'
    

    
class Contact(models.Model):
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    address = models.CharField(max_length=200)
    
    def save(self, *args, **kwargs):
        if not self.pk and Contact.objects.exists():
            raise ValidationError("Faqat bitta Contact yozuvi bolishi kerak!")
        super().save(*args, **kwargs)
    
    class Meta:
        verbose_name = "Contact"
        verbose_name_plural = "Contact"
    
    def __str__(self):
        return f'{self.phone}'