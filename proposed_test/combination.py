import itertools

keys = ['s', 'd', 'f']

print('product: ')
for i in range(11):
    result = len(list(itertools.product(keys, repeat=i)))
    print(str(i).zfill(2)+': '+str(result))

print('combination_with_replacement: ')
for i in range(11):
    result = len(list(itertools.combinations_with_replacement(keys, i)))
    print(str(i).zfill(2)+': '+str(result))
