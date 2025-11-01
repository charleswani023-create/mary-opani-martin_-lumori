from django.shortcuts import render
from django.http import HttpResponse

def mainpage(request):
    context = {
        'title': 'Main',
        'blog_title': 'Welcome to My Blog!',
        'blog_content': 'This is my first Django blog post. Stay tuned for more!',
        'image_path': 'blog/images/myphoto.jpg',  # relative to /static/
    }
    return render(request, 'index.html', context)


def aboutpage(request):
    title = "About"
    context = {'title': title}
    return render(request, 'about.html', context)

def show_allpage(request):
    title = "show_all"
    context = {'title': title}
    return render(request, 'show_all.html', context)

def blogpage(request):
    title = "blog"
    context = {'title': title}
    return render(request, 'blog.html', context)

from django.shortcuts import render

def basepage(request):
    return render(request, 'blog/base.html')
