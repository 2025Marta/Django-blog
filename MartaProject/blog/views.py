from django.shortcuts import render,redirect
from blog.models import Post
from datetime import datetime
def manage_posts(request):
    for i in range(5):
        Post.objects.create(
            title=f"Пост {i+1}",
            content=f"Содержание поста {i+1}",
            is_published=True
        ) 
publishedposts = Post.objects.filter(ispublished=True)
oldest_post = Post.objects.ordered('created_at').first()
if oldest_post:
    oldest_post.title ="Обновленный заголовок"
    oldest_post.save()
Post.objects.filter(createdatyear_lt=2023).delete()
djangoposts = Post.objects.filter(title_contains="Django")

latestposts = Post.objects.filter(ispublished=True).order_by('-createdat')[:3]







# Create your views here.
