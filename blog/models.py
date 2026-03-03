from django.db import models
from django.urls import reverse

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
    )
    # FIX #1: Added () to call the TextField constructor
    # Previously: body = models.TextField (WRONG - refers to the class itself, not an instance)
    # Corrected to: body = models.TextField() (Creates a proper field instance)
    # Without parentheses, Django cannot properly instantiate the field, causing import errors
    body = models.TextField(default='')  # FIX #2: Added default='' so migration can be created

    def __str__(self):
        return self.title
    
    def get_absolute_url(self): 
        return reverse('post_detail', args=[str(self.id)])
