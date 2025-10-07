from django.conf import settings
from os.path import join
from json import load

from django.http import JsonResponse
from django.shortcuts import render


def openapi(request):
    path = join(settings.BASE_DIR, 'static', 'spec.json')

    with (open(path, 'r', encoding='UTF-8') as f):
        response = load(f)

    return JsonResponse(response)


def render_openapi(request):
    return render(request, 'swagger.html')
