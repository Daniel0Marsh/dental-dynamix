from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from django.contrib.sitemaps.views import sitemap
from django.views.generic import RedirectView

# Sitemap configuration
from core.sitemaps import (
    StaticViewSitemap,
    PartnerSitemap,
    ProductSitemap,
    BlogPostSitemap,
)

sitemaps = {
    "static": StaticViewSitemap,
    "partners": PartnerSitemap,
    "products": ProductSitemap,
    "blog": BlogPostSitemap,
}

# URL Configuration
urlpatterns = [
    path(
        "about.html",
        RedirectView.as_view(
            url="/about/",
            permanent=True,
            query_string=True,
        ),
    ),
    path(
        "cbct-imaging.html",
        RedirectView.as_view(
            url="/partners/products/?category=cbcts",
            permanent=True,
        ),
    ),
    path('dentaldynamix-admin/', admin.site.urls),
    path('', include('branding.urls')),
    path('', include('home.urls')),
    path('', include('about.urls')),
    path(
        "our-work.html",
        RedirectView.as_view(
            url="/about/",
            permanent=True,
            query_string=True,
        ),
    ),
    path(
        "20-years-in-dentistry-ndash-whats-changed",
        RedirectView.as_view(
            url="/blog/",
            permanent=True,
            query_string=True,
        ),
    ),
    path('', include('blog.urls')),
    path('', include('campaign.urls')),
    path('', include('services.urls')),
    path("", include("it_support.urls")),
    path('', include('seo.urls')),
    path("partners/", include('partners.urls')),
    path('', include('contact.urls')),
    path("ckeditor5/", include('django_ckeditor_5.urls')),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


# configure admin titles
admin.site.site_header = "welcome to Dental Dynamix Admin"
admin.site.site_title = "Dental Dynamix"
admin.site.index_title = "Welcome to the admin area"

# Error handlers
handler400 = 'errors.views.handler400'
handler403 = 'errors.views.handler403'
handler404 = 'errors.views.handler404'
handler500 = 'errors.views.handler500'
