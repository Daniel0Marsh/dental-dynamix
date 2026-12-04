from django.urls import path
from django.views.generic import RedirectView

from . import views


app_name = "partners"


urlpatterns = [
    path(
        "",
        RedirectView.as_view(
            pattern_name="partners:products",
            permanent=True,
            query_string=True,
        ),
        name="list",
    ),

    path(
        "products/",
        views.product_list,
        name="products",
    ),

    path(
        "products/<slug:partner_slug>/<slug:slug>/",
        views.product_detail,
        name="product_detail",
    ),

    path(
        "<slug:slug>/",
        views.partner_detail,
        name="detail",
    ),
]