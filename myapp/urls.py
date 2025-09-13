from django.contrib import admin
from django.urls import path, include
from sample.views import LoginAPIView
urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", LoginAPIView.as_view(), name="api-login"),

]
