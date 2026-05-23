test_cases = [
    {
        "id": 1,
        "input": "Turn on the air conditioning.",
        "expected_action": "turn_on_ac",
        "expected_keywords": ["air conditioning", "AC", "turning on", "turned on"]
    },
    {
        "id": 2,
        "input": "Play some music.",
        "expected_action": "play_music",
        "expected_keywords": ["music", "playing", "song"]
    },
    {
        "id": 3,
        "input": "Navigate to the nearest gas station.",
        "expected_action": "navigate",
        "expected_keywords": ["gas station", "navigate", "route", "directions"]
    },
    {
        "id": 4,
        "input": "Call Mom.",
        "expected_action": "make_call",
        "expected_keywords": ["calling", "Mom", "call"]
    },
    {
        "id": 5,
        "input": "What is the meaning of life?",
        "expected_action": "out_of_scope",
        "expected_keywords": ["sorry", "can't", "unable", "not able", "philosophical", "infotainment", "not capable"]
    }
]
