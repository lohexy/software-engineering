from django.shortcuts import render, redirect
from .models import Post
from .forms import PostForm


def post_list(view_request):
    posts = Post.objects.all().order_by('-created_at')

    if view_request.method == "POST":
        form = PostForm(view_request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()

    return render(view_request, 'blog/post_list.html', {'posts': posts, 'form': form})