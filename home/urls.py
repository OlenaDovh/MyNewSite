from django.urls import path, re_path
from . import views

urlpatterns = [
    path('home/', views.home_view, name='Огляд'),
    path('about/', views.about_view, name='Про нас'),
    path('contact/', views.contact_view, name='Контакти'),
    re_path(r'^post/(?P<post_id>\d+)/$', views.post_view, name='Деталізація'),
    re_path(r'^profile/(?P<username>[A-z]+)/$', views.profile_view, name='Профіль'),
    re_path(r'^event/(?P<year>\d{4})/'
            r'(?P<month>(0[1-9]|1[0-2]))/'
            r'(?P<day>(0[1-9]|1[0-9]|2[0-9]|3[0-1]))/$',
            views.event_view, name='')
]
