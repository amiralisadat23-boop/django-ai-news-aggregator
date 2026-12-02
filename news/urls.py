from django.urls import path
from .views import ArticleListView, SourceListCreateView
urlpatterns = [path("articles/", ArticleListView.as_view(), name="article-list"), path("sources/", SourceListCreateView.as_view(), name="source-list-create")]
