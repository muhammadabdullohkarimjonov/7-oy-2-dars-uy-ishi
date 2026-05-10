from django.db import models
from datetime import datetime
from django.core.validators import FileExtensionValidator
from django.db.models import CASCADE
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name

class News(models.Model):
    name = models.CharField(max_length=250)
    text = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='images/', blank=True)
    video = models.FileField(upload_to='videos/', null=True, blank=True,
                             validators=[FileExtensionValidator(['mp4', 'avi', 'movi'], 'Faqat mp4, avi, movi turdagi vidiolarga ruhsat bor')])
    published_year = models.PositiveSmallIntegerField(db_default=datetime.now().year)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return f" Name; {self.name}"


class Comment(models.Model):
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    news = models.ForeignKey(News, on_delete=CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.text

