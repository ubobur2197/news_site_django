from django.contrib import admin
from django.urls import path
from news.views import index, post_detail, category_detail
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('post_detail/<int:pk>/', post_detail, name='post_detail'),
    path('category_detail/<int:pk>/', category_detail, name='category_detail')
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)