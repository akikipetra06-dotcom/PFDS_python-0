import sys


def count_characters(text: str):
    """Count and print character categories in text"""
    punctuation_chars = (
        "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    )
    char = len(text)
    uppercase = sum(1 for c in text if c.isupper())
    lowercase = sum(1 for c in text if c.islower())
    punctuation = sum(1 for c in text if c in punctuation_chars)
    spaces = sum(1 for c in text if c.isspace())
    digits = sum(1 for c in text if c.isdigit())

    print(f"The text contains {char} characters:")
    print(f"{uppercase} upper letters")
    print(f"{lowercase} lower letters")
    print(f"{punctuation} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


def main():
    """Parse argument or prompt user for text, and call count_characters"""
    try:
        assert len(sys.argv) <= 2, "more than one argument is provided"
        if len(sys.argv) < 2:
            print("What is the text to count?")
            text = sys.stdin.readline()
        else:
            text = sys.argv[1]
        count_characters(text)
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except KeyboardInterrupt:
        return


if __name__ == "__main__":
    main()
