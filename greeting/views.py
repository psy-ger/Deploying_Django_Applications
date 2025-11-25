from django.shortcuts import render


def home(request):
    # Simple context with a greeting and menu items
    context = {
        'title': 'Вітаю',
        'greeting': 'Ласкаво просимо до моєї простої Django-сторінки!',
        'menu': [
            ('/', 'Головна'),
            ('/about/', 'Про проєкт'),
            ('/contact/', 'Контакти'),
        ]
    }
    return render(request, 'greeting/index.html', context)


def about(request):
    return render(request, 'greeting/about.html', {'title': 'Про проєкт'})


def contact(request):
    return render(request, 'greeting/contact.html', {'title': 'Контакти'})
