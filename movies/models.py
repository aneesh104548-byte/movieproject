# from django.db import models
# from django.contrib.auth.models import User


# class Category(models.Model):
#     name = models.CharField(max_length=100, unique=True)

#     def __str__(self):
#         return self.name


# class Movie(models.Model):
#     title = models.CharField(max_length=200)
#     owner = models.ForeignKey(User, on_delete=models.CASCADE)
#     category = models.ForeignKey(Category, on_delete=models.PROTECT)

#     def __str__(self):
#         return self.title


# Create your models here.

# from django.db import models
# from django.contrib.auth.models import User

# class Category(models.Model):
#     name = models.CharField(max_length=100)
    
# #     def __str__(self):
# #         return self.name

# class Movie(models.Model):
#     title = models.CharField(max_length=250)
#     poster = models.ImageField(upload_to='posters/')
#     description = models.TextField()
#     release_date = models.DateField()
#     actors = models.CharField(max_length=500)
#     ratings = models.FloatField()
#     category = models.ForeignKey(Category, on_delete=models.CASCADE)
#     youtube_link = models.URLField() # For the trailer
#     added_by = models.ForeignKey(User, on_delete=models.CASCADE) # For owner permissions

#     def __str__(self):
#         return self.title


from django.db import models
from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)


    
from django.db import models
from django.contrib.auth.models import User


class Movie(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    poster = models.ImageField(upload_to='posters/')

    category = models.CharField(max_length=100)

    release_date = models.DateField()

    description = models.TextField()

    # created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# class Category(models.Model):
#     name = models.CharField(max_length=100)
#     title = models.CharField(max_length=250)
#     description = models.TextField()

#     def __str__(self):
#         return {},format(self.title)

# class movie(models.Model):
#     title = models.CharField(max_length=250)
#     # category = models.ForeignKey(Category, on_delete=models.CASCADE)
#     description = models.TextField()
#     release_date = models.DateField()   
#     actors = models.CharField(max_length=500)
#     ratings = models.FloatField()
#     added_by = models.ForeignKey(User, on_delete=models.CASCADE)
#     youtube_link = models.URLField()
#     poster = models.ImageField(upload_to='posters/')    
#     def __str__(self):
#         return self.title
    