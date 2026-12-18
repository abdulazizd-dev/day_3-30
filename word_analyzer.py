text = input("Enter a sentence: ")

words = text.split()

print("Characters:", len(text))
print("Words:", len(words))
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Reversed:", text[::-1])
