from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name="home"),

    path('like/<int:post_id>/', views.like_post),

    path('comment/<int:post_id>/', views.comment_post),

    path('follow/<int:user_id>/', views.follow_user),

    path('profile/<str:username>/', views.profile, name="profile"),

]