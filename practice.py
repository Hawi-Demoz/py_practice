#1, Reverse a String – Write a function that takes a string and returns it reversed (without using slicing).
def reverse_string(text):
    reversed_text=""
    for char in text:
        reversed_text=char+reversed_text
    return reversed_text
print(reverse_string("Hawi"))
    
#2, Count Vowels – Count how many vowels are in a given string.
def count_vowels(text):
    vowels="aeiou"
    count=0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count
print(count_vowels("Becky Liya"))

    