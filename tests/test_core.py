"""Basic checks that the outline builder returns the expected keys."""
from metaquerylab import build_prompt, random_outline


def test_random_outline_keys() -> None:
    outline = random_outline()
    assert "intent" in outline
    assert "subject" in outline
    assert "filter" in outline
    assert "style" in outline


def test_build_prompt_format() -> None:
    prompt = build_prompt(["audit"], ["open metrics"], ["lagging KPI"], "storyboard sketch")
    assert "Intent:" in prompt
    assert "Subject:" in prompt
    assert "Filters:" in prompt
    assert "Style:" in prompt
