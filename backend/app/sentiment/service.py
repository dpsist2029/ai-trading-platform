from dataclasses import dataclass


@dataclass(frozen=True)
class SentimentScore:
    source: str
    score: float
    confidence: float


class SentimentService:
    async def score_news(self, headline: str) -> SentimentScore:
        return SentimentScore(source="news", score=0.0, confidence=0.5)
