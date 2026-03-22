a={12, 32, 65, 56, 58}
b={23, 46, 12, 56, 66, 99}
print(a)
print(type(a))
print(len(a))
a.remove(12)
print(a)
print(a.pop(99))
a.add(24)
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
