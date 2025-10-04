# palindrome.py
def is_palindrome(text: str) -> bool:
    cleaned = ''.join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]

word = input("Enter text: ")
print("Palindrome ✅" if is_palindrome(word) else "Not a palindrome ❌")
