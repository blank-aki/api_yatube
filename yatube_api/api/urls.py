from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, GroupViewSet, CommentViewSet

router = DefaultRouter()
router.register('posts', PostViewSet, basename='posts')
router.register('groups', GroupViewSet, basename='groups')

# Для комментариев используем вложенные роутеры
posts_router = DefaultRouter()
posts_router.register(
    r'comments',
    CommentViewSet,
    basename='comments'
)

urlpatterns = [
    path('', include(router.urls)),
    # Вложенный маршрут для комментариев
    path(
        'posts/<int:post_id>/',
        include(posts_router.urls)
    ),
]
