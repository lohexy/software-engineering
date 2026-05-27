from django.shortcuts import render, redirect
from .models import Post
from .forms import PostForm


def post_list(view_request):
    timestamp_from_middleware = getattr(view_request, 'custom_timestamp', 'Немає даних')
    print(f"Зчитано у View: {timestamp_from_middleware}")

    posts = Post.objects.all().order_by('-created_at')
    return render(view_request, 'blog/post_list.html', {
        'posts': posts,
        'middleware_msg': timestamp_from_middleware
    })