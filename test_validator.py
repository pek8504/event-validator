def is_valid_action(action):
    valid_actions = ["login", "like", "comment"]
    return action in valid_actions


def test_valid():
    assert is_valid_action("login") == True


def test_invalid():
    assert is_valid_action("logout") == False