from django.db import models

# Create your models here.

class UserModel(models.Model):
    username = models.CharField(max_length=30, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username
    

class BlogPost(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField(max_length=20)
    publish_date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(UserModel, on_delete=models.CASCADE, related_name='blog_posts')
    
    def __str__(self):
        return self.title