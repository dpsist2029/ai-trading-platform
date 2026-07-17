from app.ensemble.service import EnsembleEngine, ModelVote


def test_weighted_vote() -> None:
    result = EnsembleEngine().weighted_vote(
        [ModelVote("up", 0.8, 0.02), ModelVote("down", 0.4, -0.01)],
        weights=[2, 1],
    )
    assert result.direction == "up"
    assert result.confidence > 0.5
