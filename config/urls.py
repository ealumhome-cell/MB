from django.urls import path, include
from pages.views import HomePageView

urlpatterns = [
    path("", include("pages.urls"), name="home"),
    #path("about/", AboutPageView.as_view(), name="about")
]