from django.db import models


class Post(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    author = models.CharField(max_length=150, null=True, blank=True)
    

    def __str__(self):
        return self.title if len(self.title) < 50 else f"{self.title[:50]} ..."
    
    class Meta:
        ordering = ["-created"]
        verbose_name = "Post"
        verbose_name_plural = "Postlar"

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, null=True, blank=True)
    subject = models.CharField(max_length=150, null=True, blank=True)
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}" if self.subject else self.name 
    
    class Meta:
        ordering = ["-created"]
        verbose_name = "Murojaat"
        verbose_name_plural = "Murojatlaar"