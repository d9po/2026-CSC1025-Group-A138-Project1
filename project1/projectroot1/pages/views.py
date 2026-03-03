from django.shortcuts import render

# Create your views here.
# from django.http import HttpResponse
from . models import Page

def index(request, pagename=''):
    pagename = '/' + pagename
    pg = Page.objects.get(permalink=pagename)
    context = {
	    'title': pg.title,
	    'content': pg.bodytext
    }
    return render(request, 'base.html', context)

def about(request):
    pg = Page.objects.get(permalink='/about')
    context = {
        'title': pg.title,
        'content': pg.bodytext
    }
    return render(request, 'base.html', context)


#def about(request):
    pg = Page.objects.get(permalink='/about')
    return HttpResponse(pg.bodytext)

#def extra(request):
    pg = Page.objects.get(permalink='/extra')
    return HttpResponse(pg.bodytext)