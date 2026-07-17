from dataclasses import dataclass


@dataclass(frozen=True)
class ModelVote:
    direction: str
    confidence: float
    expected_return: float


class EnsembleEngine:
    def weighted_vote(self, votes: list[ModelVote], weights: list[float] | None = None) -> ModelVote:
        if not votes:
            raise ValueError("At least one vote is required")
        weights = weights or [1.0] * len(votes)
        total = sum(weights)
        up_score = sum(w * v.confidence for v, w in zip(votes, weights, strict=True) if v.direction == "up")
        down_score = sum(w * v.confidence for v, w in zip(votes, weights, strict=True) if v.direction == "down")
        direction = "up" if up_score >= down_score else "down"
        confidence = max(up_score, down_score) / total
        expected_return = sum(w * v.expected_return for v, w in zip(votes, weights, strict=True)) / total
        return ModelVote(direction=direction, confidence=confidence, expected_return=expected_return)
