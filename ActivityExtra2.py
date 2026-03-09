word = input("Enter any word: ")
for i in word:
    if i in "aeiouAEIOU":
        print("First vowel FOUND!", i)
        break
    else:
        print("Vowel NOT found!")