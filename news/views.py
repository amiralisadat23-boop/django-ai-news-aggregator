from rest_framework import generics, permissions
from .models import Article, Source
from .serializers import ArticleSerializer, SourceSerializer
class ArticleListView(generics.ListAPIView):
    serializer_class = ArticleSerializer
    permission_classes = [permissions.AllowAny]
    queryset = Article.objects.select_related("source").prefetch_related("tags").all()
    def get_queryset(self):
        qs = super().get_queryset()
        search = self.request.query_params.get("search")
        if search: qs = qs.filter(title__icontains=search)
        source = self.request.query_params.get("source")
        if source: qs = qs.filter(source_id=source)
        return qs
class SourceListCreateView(generics.ListCreateAPIView):
    serializer_class = SourceSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Source.objects.all()
