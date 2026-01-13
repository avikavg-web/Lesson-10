word = input("What is your word: ")

for i in range(len(word) - 1,  -1, -1):
    print(word[i])

word1 =""
for i in word:
    word1 = i + word1
    print(word1)