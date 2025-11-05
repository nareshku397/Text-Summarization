import os
import logging
from typing import List
from transformers import pipeline, Pipeline

# Configure logger
logger = logging.getLogger("summarizer.model")

# Environment variable to change model easily
MODEL_NAME = os.getenv("HF_MODEL", "facebook/bart-large-cnn")

def load_summarizer() -> Pipeline:
    """Load the Hugging Face summarization pipeline."""
    logger.info("Loading summarization pipeline: %s (CPU mode)", MODEL_NAME)
    return pipeline("summarization", model=MODEL_NAME, device=-1) 

class Summarizer:
    """Wrapper class for summarization pipeline."""

    def __init__(self):
        self.pipe = load_summarizer()

    def summarize_batch(self, texts: List[str], **kwargs) -> List[str]:
        """Summarize a batch of input texts."""
        results = self.pipe(texts, truncation=True, **kwargs)
        return [r["summary_text"] for r in results]

# Global instance to reuse across requests
summarizer = Summarizer()
