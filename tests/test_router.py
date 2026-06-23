from app.router import SemanticRouter

router = SemanticRouter()


def test_weather():
    result = router.route("What's the weather like today?")
    assert result["route"] == "weather"
    print("✅ Weather test passed")


def test_restaurant():
    result = router.route("Find me a good place to eat")
    assert result["route"] == "restaurant"
    print("✅ Restaurant test passed")


def test_greeting():
    result = router.route("Hello")
    assert result["route"] == "greeting"
    print("✅ Greeting test passed")


if __name__ == "__main__":
    try:
        test_weather()
        test_restaurant()
        test_greeting()
        print("\n🎉 All tests passed!")
    except AssertionError as e:
        print(f"❌ Test failed: {e}")