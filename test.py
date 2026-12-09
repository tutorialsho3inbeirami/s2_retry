from . import python_ci

def test_say_hello():
    assert python_ci.say_hello() == 'Hello! World'