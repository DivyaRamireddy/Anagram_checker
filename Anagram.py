# anagram_checker.py
# -------------------------------------
# Author: Divya Reddy
# Description: A Python program to check whether two strings are anagrams of each other

def is_anagram(str1, str2):
    """Check if two strings are anagrams."""
    # Remove spaces and convert to lowercase
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()

    # Compare sorted characters
    return sorted(str1) == sorted(str2)


def main():
    print("🔤 Anagram Checker 🔤")
    print("-" * 35)
    
    str1 = input("Enter the first word or phrase: ")
    str2 = input("Enter the second word or phrase: ")

    if is_anagram(str1, str2):
        print(f"\n✅ '{str1}' and '{str2}' are Anagrams!")
    else:
        print(f"\n❌ '{str1}' and '{str2}' are NOT Anagrams.")
    
    print("-" * 35)
    print("Program completed successfully.")


if __name__ == "__main__":
    main()
