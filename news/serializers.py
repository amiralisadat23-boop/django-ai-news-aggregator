from rest_framework import serializers
from .models import Article, Source
class SourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Source
        fields = ["id", "name", "feed_url", "is_active", "last_fetched_at"]
        read_only_fields = ["id", "last_fetched_at"]
class ArticleSerializer(serializers.ModelSerializer):
    tags = serializers.SlugRelatedField(many=True, read_only=True, slug_field="name")
    source_name = serializers.CharField(source="source.name", read_only=True)
    class Meta:
        model = Article
        fields = ["id", "source", "source_name", "title", "url", "summary", "author", "published_at", "tags"]
