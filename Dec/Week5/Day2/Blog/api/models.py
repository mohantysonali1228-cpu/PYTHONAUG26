
from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    gender = models.CharField(max_length=20)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username


class Blog(models.Model):
      user = models.ForeignKey(
            User,
            on_delete=models.CASCADE,
            related_name="blogs"
        )
      title = models.CharField(max_length=225)
      content = models.CharField(max_length=215)
      created_at =models.DateTimeField(auto_now_add=True)
      updated_at = models.DateTimeField(auto_now=True)
      
      

      def __str__(self):
        return self.title
