from django.shortcuts import render
from django.http import FileResponse, Http404
from .context_processors import branding as branding_context
from home.models import HomePage

def favicon(request):
    site_branding = branding_context(request)["branding"]
    if not site_branding or not site_branding.favicon:
        raise Http404("Favicon unavailable")

    try:
        icon_file = site_branding.favicon.open("rb")
    except FileNotFoundError as exc:
        raise Http404("Favicon unavailable") from exc

    return FileResponse(icon_file, content_type="image/x-icon")


def remote_support(request):
    home_page = HomePage.objects.first()

    return render(
        request,
        "remote_support.html",
        {
            "home": home_page,
        },
    )
