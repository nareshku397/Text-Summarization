from cachetools import TTLCache
import hashlib
import logging

logger = logging.getLogger("summarizer.cache")

_cache = TTLCache(maxsize=1024, ttl=300)  # 5 min TTL

def _key_for(text: str, **params) -> str:
    h = hashlib.sha256()
    h.update(text.encode("utf-8"))
    for k, v in sorted(params.items()):
        h.update(f"|{k}={v}".encode("utf-8"))
    return h.hexdigest()

def get(text: str, **params):
    key = _key_for(text, **params)
    value = _cache.get(key)
    if value is not None:
        logger.debug("Cache hit")
    return value

def set(text: str, summary: str, **params):
    key = _key_for(text, **params)
    _cache[key] = summary
