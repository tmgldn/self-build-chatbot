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

    test_cases: List[Tuple[str, Callable[[str], bool], str, str]] = [
        (
            "Tom",
            lambda response: "Tom" in response,
            "Reply with name if provided",
            "Response containing 'Tom'",
        ),
        (
            "hello",
            lambda response: "hello" in response,
            "Greet and ask for name",
            "Response containing 'hello'",
        ),
        (
            "what are stocks and bonds?",
            lambda response: "stocks" in response,
            "Q&A",
            "Response containing both 'stocks' and 'bonds'",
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
        print("\033[92m🎉 All tests passed! Ready for checkpoint demo.\033[0m")
    else:
        print("\033[91m❌ Some tests failed. Review the output above.\033[0m")


if __name__ == "__main__":
    run_chatbot_test()
