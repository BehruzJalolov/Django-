from urllib import request

from django.http import HttpResponse
from django.shortcuts import render
from django.db.models import Avg
from .models import Category, Post, Rating,Comment




def home_page(request):
    categories = Category.objects.all()
    posts = Post.objects.all()
    comments = Comment.objects.all()
    data = {
        'categories': categories,
        'posts': posts,
        'comments': comments,
    }
    return render(request = request, template_name = "index.html", context= data)



def detail_page(request, post_id):
    categories = Category.objects.all()
    post = Post.objects.get(id = post_id)

    # O'rtacha ratingni hisoblash (0-5)
    avg_rating = post.ratings.aggregate(avg=Avg('value'))['avg'] or 0
    avg_rating = round(avg_rating)  # Yaxlitlash

    filled_stars = range(avg_rating)          # To'liq yulduzlar
    empty_stars = range(5 - avg_rating)  
    
    
    if request.method == 'POST':
        name = request.POST.get('name')
        comment = request.POST.get('comment')
        if all([name, comment]):
            Comment.objects.create(
                author = name,
                comment = comment,
                post = post
            )

    return render(request, "detail.html", context={
        "post": post,
        'categories': categories,
        'avg_rating': avg_rating,
        'filled_stars': filled_stars,
        'empty_stars': empty_stars,
    })


    
    
    

       