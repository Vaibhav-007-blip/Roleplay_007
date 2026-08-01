letters = ['a','s','f','g','e','i','k','o','o','u','z','w','k']
vowels = ['a','e','i','o','u']

count = 0
for word in letters:
    if word in vowels:
        count += 1

print("Number of vowels:", count)