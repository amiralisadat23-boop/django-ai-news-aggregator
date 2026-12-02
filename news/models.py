from django.db import models
class Source(models.Model):
    name = models.CharField(max_length=160)
    feed_url = models.URLField(unique=True)
    is_active = models.BooleanField(default=True)
    last_fetched_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name
class Article(models.Model):
    source = models.ForeignKey(Source, on_delete=models.CASCADE, related_name="articles")
    title = models.CharField(max_length=500)
    url = models.URLField(unique=True)
    summary = models.TextField(blank=True)
    author = models.CharField(max_length=200, blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    content_hash = models.CharField(max_length=64, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-published_at", "-created_at"]
    def __str__(self): return self.title
class Tag(models.Model):
    name = models.SlugField(max_length=60, unique=True)
    articles = models.ManyToManyField(Article, related_name="tags", blank=True)
    def __str__(self): return self.name
