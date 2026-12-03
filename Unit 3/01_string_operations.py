# String operations and methods

sentence = input("Enter a sentence: ")

print("Length:", len(sentence))
print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Without extra spaces:", sentence.strip())

old_word = input("Enter word to replace: ")
new_word = input("Enter new word: ")
print("After replacement:", sentence.replace(old_word, new_word))

character = input("Enter a character to count: ")
print("Occurrences:", sentence.count(character))

start_text = input("Enter starting text to check: ")
end_text = input("Enter ending text to check: ")
print("Starts with:", sentence.strip().startswith(start_text))
print("Ends with:", sentence.strip().endswith(end_text))

print("Concatenation:", sentence + " Python")
print("Repetition:", sentence * 2)
print("'Python' present:", "Python" in sentence)
