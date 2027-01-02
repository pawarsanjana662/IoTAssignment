letters = ['a', 'b', 'c', 'd', 'e']
print("Original list:", letters)

index_b = letters.index('b')
letters[index_b:index_b + 1] = [1, 2, 3]

print("Updated list:", letters)
