"""python-goof: a small product catalog on Django, with old dependencies on purpose. For the auto-heal demo only."""
import io
import os
import sys
from pathlib import Path

import requests
import yaml
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse, JsonResponse
from django.urls import path
from jinja2 import Template
from PIL import Image

PRODUCTS = yaml.safe_load((Path(__file__).parent / "products.yaml").read_text())
PAGE = Template("<h1>python-goof</h1><ul>{% for p in products %}<li>{{ p.name }}: {{ p.price }}</li>{% endfor %}</ul>", autoescape=True)

settings.configure(DEBUG=False, ALLOWED_HOSTS=["*"], ROOT_URLCONF=__name__, SECRET_KEY=os.environ.get("SECRET_KEY") or os.urandom(32).hex())


def home(request):
    return HttpResponse(PAGE.render(products=PRODUCTS))


def products(request):
    return JsonResponse({"products": PRODUCTS})


def thumbnail(request):
    out = io.BytesIO()
    Image.new("RGB", (64, 64), "teal").save(out, "PNG")
    return HttpResponse(out.getvalue(), content_type="image/png")


def rates(request):
    if not os.environ.get("RATES_URL"):
        return JsonResponse({"error": "RATES_URL is not set"}, status=404)
    return JsonResponse(requests.get(os.environ["RATES_URL"], timeout=5).json())


urlpatterns = [path("", home), path("products", products), path("thumbnail", thumbnail), path("rates", rates)]

if __name__ == "__main__":
    execute_from_command_line([sys.argv[0], "runserver", "0.0.0.0:8080", "--noreload"])
