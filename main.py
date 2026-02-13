# zavd 1
text = input("Введіть текст: ")

count = 0

for symbol in text:
    if symbol in ".!?":
        count += 1

print(f"Кількість речень: {count}")

# zavd 2
text = input("Введіть рядок: ")

text = text.lower()
clean_text = ""

for symbol in text:
    if symbol != " ":
        clean_text += symbol


if clean_text == clean_text[::-1]:
    print("Це паліндром")
else:
    print("Це не паліндром")

# zavd 3
text = input("Введіть текст: ")

result = ""
word = ""

for symbol in text:
    
    if symbol != " ":
        word += symbol
    else:
        lower_word = word.lower()
        
        if lower_word == "if" or lower_word == "else" or lower_word == "for" or lower_word == "while" or lower_word == "def" or lower_word == "return":
            result += word.upper()
        else:
            result += word
        
        result += " "
        word = ""

# перевірка останнього слова
lower_word = word.lower()

if lower_word == "if" or lower_word == "else" or lower_word == "for" or lower_word == "while" or lower_word == "def" or lower_word == "return":
    result += word.upper()
else:
    result += word

print(result)

# zavd 4
text = input("Введіть рядок: ")
char1 = input("Перший символ: ")
char2 = input("Другий символ: ")

start = -1
end = -1

for i in range(len(text)):
    if text[i] == char1 and start == -1:
        start = i
    if text[i] == char2 and start != -1:
        end = i
        break

if start != -1 and end != -1:
    result = text[:start] + text[end+1:]
    print(result)
else:
    print(text)

# zavd 5
text = input("Введіть текст: ")
bad = input("Введіть символи: ")

result = ""
word = ""
remove = False

for symbol in text:
    
    if symbol != " ":
        word += symbol
        if symbol in bad:
            remove = True
    else:
        if not remove:
            result += word + " "
        word = ""
        remove = False

if not remove:
    result += word

print(result)

# zavd 6
text = input("Введіть текст: ")

result = ""
word = ""

i = len(text) - 1

while i >= 0:
    
    if text[i] != " ":
        word = text[i] + word
    else:
        if word != "":
            result += word + " "
        word = ""
    
    i -= 1

if word != "":
    result += word

print(result)
