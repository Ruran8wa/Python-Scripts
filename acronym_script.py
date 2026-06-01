def acronym():
    acronym_word = input("Enter the words whose acronyms you want: ")
    words = acronym_word.split()
    result = ""
    for word in words:
        result += word[0]
    print(f"Your Acronym is: {result}")

if __name__ == "__main__":
    acronym()
