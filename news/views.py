from django.shortcuts import render, get_object_or_404
from .models import Category, Post

# Create your views here.
def index(request):
    posts = Post.objects.all()
    categories = Category.objects.all()
    context = {
        'title': 'News Website',
        'posts' : posts,
        'categories': categories,
    }
    return render(request, template_name='index.html', context=context)

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)

    context = {
        'post': post,
    }

    return render(request, template_name='post_detail.html', context=context)


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category_id=pk)


    context = {
        'category': category,
        'posts': posts,
    }

    return render(request, template_name='category_detail.html', context=context)


