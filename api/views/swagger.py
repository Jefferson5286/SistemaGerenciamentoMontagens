from django.shortcuts import render


def render_swagger(request, *args):
    return render(request, 'swagger.html')
