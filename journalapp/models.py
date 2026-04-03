from django.db import models
from ckeditor.fields import RichTextField



# Create your models here.


class faq(models.Model):
    question=models.TextField()
    answer=models.TextField()
    def __str__(self):
        return self.question

class user_register(models.Model):
    Name=models.CharField(max_length=100)
    Email=models.EmailField()
    Password=models.CharField(max_length=100)
    age=models.CharField(max_length=3,null=True, blank=True)
    profile_picture = models.ImageField(null=True, blank=True)
    username=models.CharField( null=True, blank=True)
    gender=models.CharField( max_length=20, null=True, blank=True)
    pincode=models.CharField( max_length=6, null=True, blank=True)
    country=models.CharField( null=True, blank=True)
    phonenumber=models.CharField(max_length=10, null=True, blank=True)
    address=models.TextField( null=True, blank=True)
    bio=models.TextField( null=True, blank=True)
    interests=models.TextField( null=True, blank=True)
    dob=models.DateField( null=True, blank=True)
    def __str__(self):
        return self.Email




class Category(models.Model):
    category_Name=models.CharField(max_length=100)
    
    def __str__(self):
        return self.category_Name

class Journal(models.Model):
    user=models.ForeignKey(user_register, on_delete=models.CASCADE)
    Title=models.CharField(max_length=200)
    Content=models.TextField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    mood_choices = models.CharField (max_length=50, blank=True) # happy, sad etc 
    image = models.ImageField (upload_to='journal/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_favorite = models.BooleanField(default=False)
    VISIBILITY_CHOICES = [
    ('Private', 'Private'),
    ('Public', 'Public'),
]
    visibility = models.CharField(
        max_length=10,
        choices=VISIBILITY_CHOICES,
        default='Private'
    )
    def __str__(self):
        return self.Title



class reviews(models.Model):
    title=models.CharField(max_length=100)
    content=models.TextField()
    

class Blog(models.Model):
    title=models.CharField(max_length=400)
    Description=RichTextField()
    Author=models.CharField(max_length=30)
    image=models.ImageField(upload_to='blog/' , null=True, blank=True)
    created_at=models.DateField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(blank=True, null=True)
    
    def __str__(self):
        return self.title

class Video(models.Model):
    title=models.CharField(max_length=200)
    Description=models.TextField()
    video_file=models.FileField(upload_to='videos/')
    thumbnail=models.ImageField(upload_to='videos/' , null=True, blank=True)
    created_at=models.DateField(auto_now_add=True)
    published_at = models.DateTimeField(blank=True, null=True)
    
    def __str__(self):
        return self.title
    

class Conversation(models.Model):
    user_input = models.CharField(max_length=255)
    bot_response = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"User: {self.user_input} | Bot: {self.bot_response}"
    





  
