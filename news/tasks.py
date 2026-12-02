import hashlib
import logging
import feedparser
from celery import shared_task
from django.utils import timezone
from .models import Article, Source
logger = logging.getLogger(__name__)
@shared_task
def fetch_source(source_id):
    source = Source.objects.get(pk=source_id, is_active=True)
    feed = feedparser.parse(source.feed_url)
    created = 0
    for entry in feed.entries:
        url = entry.get("link")
        title = entry.get("title", "Untitled")
        if not url: continue
        digest = hashlib.sha256((title + url).encode("utf-8")).hexdigest()
        _, was_created = Article.objects.get_or_create(url=url, defaults={"source": source, "title": title, "summary": entry.get("summary", ""), "author": entry.get("author", ""), "content_hash": digest})
        created += int(was_created)
    source.last_fetched_at = timezone.now()
    source.save(update_fields=["last_fetched_at"])
    logger.info("Fetched %s: %s new articles", source.name, created)
    return created
