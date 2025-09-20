"""
URL configuration for metanit project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path, re_path, include
from hello import views

# product_patterns = [
#     path('', views.products),
#     # path('new', views.new),
#     # path('top', views.top),
#     path('comments', views.comments),
#     path('questions', views.questions),
# ]

urlpatterns = [
    # path('', views.index),
    # path('about', views.about),
    # path('contact', views.contact),
    # re_path(r'^about', views.about),
    # re_path(r'^contact', views.contact),
    # path('about', views.about, kwargs={'name': 'Tom', 'age': 38}),
    # path('index', views.index),
    # path('',views.index),
    # path('user', views.user),
    # path('user/<name>', views.user),
    # path('user/<str:name>/<int:age>', views.user),
    # re_path(r'^user/(?P<name>\D+)/(?P<age>\d+)', views.user),
    # re_path(r'^user/(?P<name>\D+)', views.user),
    # re_path(r'^user', views.user),

    # path('', views.index),
    # path('products/', include(product_patterns)),
    # path('products/<int:id>/', include(product_patterns)),
    # path('', views.index),
    # path('user/', views.user),

    # path('', views.index),
    # path("about/", views.about),
    # path('contact/', views.contact),
    # path("details", views.details),

    # path('index/<int:id>', views.index),
    # path('access/<int:age>', views.access),

    # path('', views.index),

    # path('set', views.set),
    # path('get', views.get),

    # path('', views.index),

    # path('userForm', views.index),
    # path('user/', views.userForm),
    # path('student/', views.userForm),

    path('register/', views.register, name='register'),
]