from django.contrib import admin
from django.urls import path, include
from mainapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('adminlogin/', views.login, name='adminlogin'),  # alias for admin login
    path('adminapp/', include('adminapp.adminurls')),
    path('userapp/', include('userapp.userurls')),
    path('book_details/<int:id>/', views.book_details, name='book_details'),
    path('search/', views.search_book, name='search_book'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
