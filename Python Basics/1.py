# take a string input and count its vowels.
print("enter a number")
number=input()

vowels=0
for i in number:
    if i in 'aeiou':
        vowels+=1
print(vowels)