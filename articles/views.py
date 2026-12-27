from django.http import HttpResponse

from articles.models import Articles

# Create your views here.


def articles_list(r):
    articles = Articles.objects.filter(title="article")

    text = "<h1> List of articles: </h1>"

    for i in articles:
        text += (
            f"<br>{i.title}: {i.text[:5]} :  {i.price}  :{i.created_at.strftime('%Y-%m-%d')} : {i.status[:2]}<br>"
        )

    return HttpResponse(text)

