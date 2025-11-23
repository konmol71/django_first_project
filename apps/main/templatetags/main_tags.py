from django.template import Library

from django.urls import reverse


register = Library()

# /about/
@register.simple_tag()
def get_pages_urls(request):
    urls_names = [
        'home',
        'deals',
        'reservations',
        'login' if not request.user.is_authenticated else 'logout'
    ]
    urls = {url: [reverse(url), reverse(url) == request.path]
            for url in urls_names}
    return urls
