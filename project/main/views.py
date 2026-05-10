from django.shortcuts import render, redirect
from .models import Category, News
from django.http import HttpRequest
from .forms import NewsForm, CommentForm

def home(requests):
    categorys = Category.objects.all()
    news = News.objects.all()
    context = {
        'categorys': categorys,
        'news': news
    }
    return render(requests, 'main/index.html', context)

def news_by_category(requests, category_id):
    categorys = Category.objects.all()
    news = News.objects.filter(category_id= category_id)
    context = {
        'categorys': categorys,
        'news': news
    }
    return render(requests, 'main/index.html', context)

def news_detail(requests, news_id):
    news = News.objects.get(id = news_id)
    categorys = Category.objects.all()
    context = {
        'news': news,
        'categorys': categorys,
        'form': CommentForm()
    }
    return render(requests, 'main/detail.html', context)


def add_news(request: HttpRequest):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = NewsForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                news = form.save()
                return redirect('news_detail', news_id=news.pk)
        else:
            form = NewsForm()
        context = {
            'form': form
        }
        return render(request, 'main/add_news.html', context)
    else:
        return redirect('home')


def update_news(request, news_id: int):
    news = News.objects.get(id=news_id)
    if request.method == 'POST':
        form = NewsForm(data=request.POST, files=request.FILES, instance=news)
        if form.is_valid():
            form.save()
            return redirect('news_detail', news_id=news_id)

    form = NewsForm(instance=news)
    context = {
        'form': form
    }
    return render(request, 'main/add_news.html', context)

def delete_news(request, news_id: int):
    news = News.objects.get(id=news_id)
    if request.method == 'POST':
        news.delete()
        return redirect('home')
    context = {
        'news': news
    }
    return render(request, 'main/confirm_delete.html', context)