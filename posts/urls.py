from django.urls import path
from . import views

urlpatterns= [
    path('',views.home,name = "home"),
    path('<int:id>/',views.post,name = "posts"),
    path('tags/<int:id>/',views.Tags,name="tag"),
    path('search/',views.search,name="search"),
    path('category/<int:pk>/',views.category_posts,name='category-posts'),
   # path('google/',views.google)
]