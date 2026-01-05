from django.urls import path
from .import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.indexpage),
    path('login',views.loginuser, name="login"),
    path('admission',views.admission, name="admission"),
    path('display', views.display, name="display"),
    path('update', views.updateuser, name="update"),    
    path('delete/<int:id>/', views.deleteRecord, name="delete"),
    path('editRecord/<int:id>/',views.editRecord, name="editRecord")
]
if settings.DEBUG:
    urlpatterns+= static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns+=static(settings.STATIC_URL, document_root= settings.STATIC_ROOT)