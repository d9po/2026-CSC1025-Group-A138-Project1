from django.shortcuts import render

# Create your views here.
# from django.http import HttpResponse
from . models import Page
from datetime import date

def index(request, pagename=''):
    pagename = '/' + pagename
    pg = Page.objects.get(permalink=pagename)
    t = date.today()
    month = t.strftime('%B')
    year = t.year
    day = t.strftime('%A')
    context = {
	    'title': pg.title,
	    'content': pg.bodytext,
        'last_updated': pg.update_date,
		'page_list': Page.objects.all(),
        'time_of_year': f"{day} {month} {year}",
    }
    return render(request, 'pages/page.html', context)

#def about(request):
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