from django.db import models

class BlogCategory(models.Model):
    name = models.CharField(max_length=150)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "BlogCategory"
        verbose_name_plural = "BlogCategory"
        
    def __str__(self):
        return self.name
    
class Blog(models.Model):
    title = models.CharField(max_length=120)
    image = models.FileField(upload_to="blog/")
    desc = models.TextField()
    category = models.ForeignKey(BlogCategory, on_delete=models.CASCADE)
    create_at = models.DateTimeField(auto_now=True)
    comment = models.PositiveSmallIntegerField(default=0)
    
    class Meta:
        verbose_name = "Blog"
        verbose_name_plural = "Blog"
    
    def __str__(self):
        return f'{self.title}'