from django.urls import path
from .views import news_detail, home, news_by_category, add_news, update_news, delete_news

urlpatterns = [
    path('', home, name='home'),
    path('category/<int:category_id>/', news_by_category, name='news_by_category'),
    path('news/add/', add_news, name='add_news'),
    path('news/<int:news_id>/', news_detail, name='news_detail'),
    path('news/<int:news_id>/update/', update_news, name='update_news'),
    path('news/<int:news_id>/delete/', delete_news, name='delete_news'),

]