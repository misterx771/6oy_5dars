from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Blog

@login_required
def blog(request):
    
    context = {
        "blogs": Blog.objects.all()
    }
    
    return render(request, 'blog/blog.html', context=context)

@login_required
def single_blog(request, pk):
    
    data = {
        "blog": Blog.objects.get(id=pk),
    }
    return render(request, 'blog/single-blog.html', context=data)