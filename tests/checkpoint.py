from typing import Callable, List, Tuple
from src.main.start import Chatbot


def run_chatbot_test() -> None:
    captured_output: List[str] = []

    def mock_print(text: str) -> None:
        captured_output.append(text)

    class MockInput:
        def __init__(self):
            self.responses: List[str] = []

        def __call__(self, _: str) -> str:
            return self.responses.pop(0)

    mock_input = MockInput()

    def send_and_check(
        input_str: str,
        check_func: Callable[[str], bool],
        chatbot: Chatbot,
    ) -> Tuple[bool, str]:
        mock_input.responses = [input_str, "quit"]
        captured_output.clear()
        chatbot.run()

        response_lines = [
            line for line in captured_output if "Hey! What's your name?" not in line
        ]
        response = "\n".join(response_lines).strip()
        if response.startswith("Bot: "):
            response = response[5:].strip()
        return check_func(response), response

    test_cases: List[Tuple[str, Callable[[str], bool], str, str]] = [
        (
            "hello",
            lambda _: False,
            "Greet and ask for name",
            "Response containing 'hello' or 'what's your name'",
        ),
        (
            "what are stocks and bonds?",
            lambda _: False,
            "Q&A",
            "Response containing both 'stocks' and 'bonds'",
        ),
    ]

    bot = Chatbot(mock_input, mock_print)
    results: List[Tuple[str, bool, str, str, str]] = []

    for user_input, check_func, description, expected_pattern in test_cases:
        success, actual_response = send_and_check(user_input, check_func, bot)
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
