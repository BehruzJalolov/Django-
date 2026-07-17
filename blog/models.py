from django.db import models

# Create your models here.



class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    
    
    def __str__(self):
        return str(self.name)
    
class Tag(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    
    
    def __str__(self):
        return str(self.name)
    
    
class Post(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    author = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="categories")
    tags = models.ManyToManyField(Tag, blank=True)
    views = models.PositiveIntegerField(default=0)
    published_date = models.DateTimeField(verbose_name="published date", auto_now_add=True)
    published = models.BooleanField(default=True)
    on_top = models.BooleanField(default=False)
    
    
     
    def __str__(self):
        return str(self.title)
class Comment(models.Model):
    author = models.CharField(verbose_name="Comment Author",blank = False, max_length=100)
    comment = models.TextField(verbose_name="Comment",blank = False)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    
    
     
    def __str__(self):
        return str(self.author)
    
    
    
class Rating(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="ratings")
    value = models.PositiveSmallIntegerField(verbose_name="Rating Value", default = 0)
    
    def __str__(self):
        return str(self.value)

    