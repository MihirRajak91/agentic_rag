from workflow_planner.prompt_builder import build_prompt


def test_build_prompt_contains_user_request():
    prompt = build_prompt("Test request", set())
    assert "Test request" in prompt
