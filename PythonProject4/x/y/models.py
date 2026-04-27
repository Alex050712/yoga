from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100, unique=True)
    text = models.TextField()
    url = models.URLField(null=True, blank=True)
    url2 = models.URLField(null=True, blank=True)
    url3 = models.URLField(null=True, blank=True)


