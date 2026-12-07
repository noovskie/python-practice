message = input()
key = int(input())

encrypted_message = ""

for letter in message:
    if letter == " ":
        encrypted += " "
    else:
        new_letter = chr((ord(letter) - ord("A") + key) % 26 + ord("A"))
        encrypted += new_letter

print(encrypted)





