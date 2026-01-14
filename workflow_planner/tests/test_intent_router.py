from workflow_planner.intent_router import route_intent


def test_route_intent_basic():
    intents = route_intent("Extract data from user accounts")
    assert "data_extraction" in intents
    assert "user_mgmt" in intents
