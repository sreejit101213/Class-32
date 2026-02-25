class Flashcard:
    def __init__(self, words, meaning):
        self.words = words
        self.meaning = meaning

    def __str__(self):
        return self.words+' ('+self.meaning+')'
    
flash = []
print ("______WELCOME TO FLASHCARD CREATOR_________")

while True:
    word = input("Enter the word: ")
    meaning = input("Enter the meaning: ")

    flash.append(Flashcard(word, meaning))
    option = int(input("Do you want to add more flashcards? (1 for Yes, 0 for No): "))

    if (option == 0):
        break
    else:
        continue

print ("\nYour flashcards: ")
for f in flash:
    print (">",f)
