import copy

orig = [1, 2, [3, 4]]
shallow = copy.copy(orig)
deep = copy.deepcopy(orig)

deep[2].append(99)
print("Original after deep edit:", orig)
print("Deep copy:", deep)

shallow[2].append(55)
print("Original after shallow edit:", orig)
