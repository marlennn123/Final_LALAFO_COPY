from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=20, unique=True)
    category_image = models.ImageField(upload_to='cat_images')

    def __str__(self):
        return self.category_name


class Product(models.Model):
    product_name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    price = models.PositiveIntegerField()
    phone_number = PhoneNumberField(null=True, blank=True)
    product_image = models.ImageField(upload_to='images/', null=True, blank=True)
    city = models.CharField(max_length=20)
    original = models.BooleanField(default=False)
    description = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name