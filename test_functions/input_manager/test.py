l = []
l.append('pm')

for i in range(5):
    tmp = 'p'+str(i)
    l.append(tmp)
    tmp = 'm'+str(i)
    l.append(tmp)

out = tuple(l)
print(out)