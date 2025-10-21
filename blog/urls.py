from django.urls import path
from .views import blog, single_blog

app_name = "blog"

urlpatterns = [
    path("", blog, name="blog"),
    path("<int:pk>/", single_blog, name="single-blog")
]