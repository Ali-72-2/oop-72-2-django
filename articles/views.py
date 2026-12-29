from django.http import HttpResponse

from articles.models import Articles

# Create your views here.


def articles_list(r):
    articles = Articles.objects.all()

    text = "<h1> List of articles: </h1>"

    for i in articles:
        text += (
            f"<br>{i.title}: {i.text[:5]} : {i.status} : {i.price} {i.currency}  {i.created_at.strftime('%Y-%m-%d')}<br>"
        )

    return HttpResponse(text)

