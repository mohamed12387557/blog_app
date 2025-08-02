from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/new/', views.post_create, name='post_create'),
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    path('post/<int:pk>/delete/', views.post_delete, name='post_delete'),
    path('post/<int:pk>/comment/', views.add_comment, name='add_comment'),
    path('comment/<int:comment_id>/edit/', views.edit_comment, name='edit_comment'),
    path('comment/<int:comment_id>/delete/', views.delete_comment, name='delete_comment'),
    path('post/<int:pk>/like/', views.toggle_like, name='toggle_like'),
    path('notifications/', views.notifications, name='notifications'),
    path('notifications/read/<int:notification_id>/', views.mark_as_read, name='mark_as_read'),
    path('register/', views.register, name='register'),
]




from django.urls import path
from . import views
from .views import (
    PostListCreateAPIView,
    PostRetrieveUpdateDestroyAPIView,
    PostCommentsListAPIView,
    PostCommentCreateAPIView,
)

urlpatterns += [
    path('api/posts/', PostListCreateAPIView.as_view(), name='api_post_list_create'),
    path('api/posts/<int:pk>/', PostRetrieveUpdateDestroyAPIView.as_view(), name='api_post_detail'),
    path('api/posts/<int:pk>/comments/', PostCommentsListAPIView.as_view(), name='api_post_comments_list'),
    path('api/posts/<int:pk>/comments/add/', PostCommentCreateAPIView.as_view(), name='api_post_comment_add'),
]

