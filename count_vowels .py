def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count

text1=(input("enter your text:  "))
print(count_vowels(text1))
