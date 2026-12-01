#Word order
n = int(input())

words = []
count = {}

for i in range(n):
    word = input()

    if word in count:
        count[word] += 1
    else:
        count[word] = 1
        words.append(word)

print(len(count))

for word in words:
    print(count[word], end=" ")