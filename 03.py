import webbrowser
import time
import random
import string
import pyautogui


FORM_URL = "https://forms.gle/uXPeoEpXkdFEfRw49"


def countdown(seconds: int) -> None:
    for remaining in range(seconds, 0, -1):
        print(f"Starting in {remaining}… Focus the first field in your browser.")
        time.sleep(1)


def type_answers(answers: list[str]) -> None:
    for index, answer in enumerate(answers):
        pyautogui.typewrite(answer, interval=0.03)
        # Press Tab to go to next field, except after the last answer
        if index < len(answers) - 1:
            pyautogui.press("tab")


def generate_random_name() -> str:
    first_names = [
        "Alex", "Sam", "Jamie", "Taylor", "Jordan", "Casey", "Riley", "Quinn",
        "Avery", "Morgan", "Dana", "Cameron", "Logan", "Rowan", "Elliot"
    ]
    last_names = [
        "Smith", "Lee", "Kim", "Garcia", "Brown", "Patel", "Singh", "Martinez",
        "Davis", "Miller", "Wilson", "Anderson", "Thomas", "Jackson", "White"
    ]
    return f"{random.choice(first_names)} {random.choice(last_names)}"


def generate_random_email() -> str:
    providers = ["example.com", "mail.com", "test.org", "demo.net"]
    username = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{username}@{random.choice(providers)}"


def generate_random_sentence(min_words: int = 3, max_words: int = 8) -> str:
    word_bank = [
        "alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel",
        "india", "juliet", "kilo", "lima", "mike", "november", "oscar", "papa",
        "quebec", "romeo", "sierra", "tango", "uniform", "victor", "whiskey",
        "xray", "yankee", "zulu"
    ]
    num_words = random.randint(min_words, max_words)
    words = [random.choice(word_bank) for _ in range(num_words)]
    sentence = " ".join(words)
    return sentence.capitalize()


def generate_random_number_string(min_value: int = 1, max_value: int = 9999) -> str:
    return str(random.randint(min_value, max_value))


def build_random_answers(num_fields: int) -> list[str]:
    generators = [
        generate_random_name,
        generate_random_email,
        generate_random_sentence,
        generate_random_number_string,
    ]
    random_answers: list[str] = []
    for _ in range(num_fields):
        generator = random.choice(generators)
        random_answers.append(generator())
    return random_answers


def main() -> None:
    print("Opening the Google Form in your default browser…")
    webbrowser.open(FORM_URL, new=2)

    # Ask how many fields should be filled
    try:
        num_fields_raw = input("How many text fields should I fill with dummy data? (default 5): ")
        num_fields = int(num_fields_raw) if num_fields_raw.strip() else 5
    except ValueError:
        num_fields = 5

    input("\nPress Enter when the form is fully loaded and the first field is visible… ")

    # Try to bring focus to the page by clicking near the center
    screen_width, screen_height = pyautogui.size()
    center_x, center_y = screen_width // 2, screen_height // 2
    pyautogui.click(center_x, center_y)

    countdown(3)

    # Build random dummy answers for the requested number of fields
    answers = build_random_answers(num_fields)

    print("Typing answers now. Move your mouse to the top-left corner of the screen to abort.")
    try:
        type_answers(answers)
        print("Done typing answers. Review and submit manually.")
    except KeyboardInterrupt:
        print("Cancelled by user.")


if __name__ == "__main__":
    main()


