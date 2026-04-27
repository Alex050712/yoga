from django.http import HttpResponse
from django.shortcuts import render, loader
from django.template.context_processors import request
from django.template.loader import render_to_string
from django.template import Template

from .models import Post




def post(request):
    all = []
    for post in Post.objects.all():
        all.append(f'<h1><center>{post.title}</center></h1>')
        all.append(f'<h1>{post.text}</h1>')
        if post.url != None:
            all.append(f'<li>{post.url}</li>')
        if post.url != None:
            all.append(f'<li>{post.url2}</li>')
        if post.url != None:
            all.append(f'<li>{post.url3}</li>')

    return HttpResponse(all)




