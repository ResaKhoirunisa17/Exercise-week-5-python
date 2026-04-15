word = "katak"

length = len(word)
is_palindrome = True

for i in range(length // 2):
    if word[i] != word[length - i - 1]:
        is_palindrome = False

if is_palindrome:
    print("Palindrome")
else:
    print("Not a palindrome")