from typing import Callable, List, Tuple
from src.main.start import Chatbot


def run_chatbot_test() -> None:
    def mock_print(_: str) -> None:
        return

    def mock_input(_: str) -> str:
        return ""

    bot = Chatbot(mock_input, mock_print)

    def send_and_check(
        input_str: str,
        check_func: Callable[[str], bool],
    ) -> Tuple[bool, str]:
        nonlocal bot
        response = bot.run(input_str)
        return check_func(response), response

    # - [x] Hi/Hello
    # - [x] What is my name?
    # - [x] How are you?
    # - [x] What can you do?
    # - [x] What are stocks and bonds?

    test_cases: List[Tuple[str, Callable[[str], bool], str, str]] = [
        (
            "Tom",
            lambda response: "Tom" in response,
            "Reply with name",
            "Response containing 'Tom'",
        ),
        (
            "hello",
            lambda response: "Hey!" in response,
            "Greet(Hello)",
            "Response containing 'Hey!'",
        ),
        (
            "hi",
            lambda response: "Hey!" in response,
            "Greet(Hi)",
            "Response containing 'Hey!'",
        ),
        (
            "How are you?",
            lambda response: "not bad" in response.lower(),
            "Small Talk(How are you?)",
            "Response containing 'not bad'",
        ),
        (
            "what can you do?",
            lambda response: "I can" in response,
            "Discoverability",
            "Response containing 'I can'",
        ),
        (
            "What are stocks and bonds?",
            lambda response: ("stock" in response or "bond" in response),
            "Question Answering",
            "Response containing 'stock' / 'bond'",
        ),
    ]

    results: List[Tuple[str, bool, str, str, str]] = []

    for user_input, check_func, description, expected_pattern in test_cases:
        success, actual_response = send_and_check(user_input, check_func)
        results.append(
            (description, success, user_input, actual_response, expected_pattern)
        )

    passed = 0
    for description, success, user_input, actual_response, expected_pattern in results:
        if success:
            print(f"\033[92m✓ PASSED: {description}\033[0m")
            passed += 1
        else:
            print(f"\033[91m✗ FAILED: {description}\033[0m")
            print(f"\033[2m   <<test input>>: {user_input}")
            print(f"   Bot (expected): \033[0m{expected_pattern}")
            print(f"\033[2m   Bot   (actual): \033[0m\033[91m{actual_response}\033[0m")

    print(f"\n{passed}/{len(results)} tests passed")
    if passed == len(results):
        print("\033[92m🎉 All tests passed!\033[0m")
    else:
        print("\033[91m❌ Some tests failed.\033[0m")


if __name__ == "__main__":
    run_chatbot_test()
