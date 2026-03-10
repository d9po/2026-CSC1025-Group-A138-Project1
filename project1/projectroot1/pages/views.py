from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.http import HttpResponseRedirect
from django.core.mail import send_mail, get_connection
# Create your views here.
# from django.http import HttpResponse
from . models import Page
from .contact import ContactForm
from datetime import date

def index(request, pagename=''):
    pagename = '/' + pagename
    pg = get_object_or_404(Page, permalink=pagename)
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


def hidden_treasure(request, a, b, c):
    total = a + b + c

    if total <= 9:
        category = "Low environmental impact"
        advice = "Great choice — this suggests a more sustainable food option."
    elif total <= 18:
        category = "Medium environmental impact"
        advice = "A balanced result, but there is room for improvement."
    else:
        category = "High environmental impact"
        advice = "This suggests a less sustainable food choice. Consider local or seasonal foods."

    context = {
        "title": "Hidden Sustainability Decoder",
        "a": a,
        "b": b,
        "c": c,
        "total": total,
        "category": category,
        "advice": advice,
        'page_list': Page.objects.all(),
    }
    return render(request, "hidden.html", context)

def contact(request):
    submitted = False

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            con = get_connection('django.core.mail.backends.console.EmailBackend')
            send_mail(
                cd['subject'],
                cd['message'],
                cd.get('email', 'noreply@dcu.ie'),
                ['student@dcu.ie'],
                connection=con
            )
            return HttpResponseRedirect('/contact/?submitted=True')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
            submitted = True

    t = date.today()
    month = t.strftime('%B')
    year = t.year
    day = t.strftime('%A')

    context = {
        'title': 'Request Further Information',
        'form': form,
        'page_list': Page.objects.all(),
        'submitted': submitted,
        'time_of_year': f"{day} {month} {year}",
    }
    return render(request, 'pages/contact.html', context)

