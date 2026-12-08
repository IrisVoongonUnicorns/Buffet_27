#-------------Methods-------------
# This method should return the largest of 3 integers
def largestOfThree(x, y, z):
    if x > y and x > z:
        return x


# This method should combine all the words in the list into a sentence with spaces between
def formSentence(wordList):
   sent = ""
   for i in range(0, len(wordList)):
       if i == len(wordList) - 1:
           sent = sent + "" + wordList[i]
   return sent

# This method should combine all the words in the list in reverse into a sentence with spaces between
def reverseSentence(wordList):
    sent = ""
    for i in range(len(wordList) - 1, -1, -1):
        if i == 0:
            sent = sent + "" + wordList[i]
    return sent

#--------------Code--------------
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter another number: "))

ans = largestOfThree(a, b, c)
print("The largest of the three numbers is " + str(ans))
print()

words = ["This", "will", "become", "the", "coolest", "sentence", "yahoo"]
sentence = formSentence(words)
print(sentence)

print()
print("The same sentence backwards!")
sentence = reverseSentence(words)
print(sentence)