class_a = [3, 8, 15, 21]
class_b = [5, 8, 12, 30, 41]

merged = []
i = 0
j = 0
while i < len(class_a) and j < len(class_b):
    if class_a[i] <= class_b[j]:
        merged.append(class_a[i])
        i = i + 1
    else:
        merged.append(class_b[j])
        j = j + 1
merged.extend(class_a[i:])
merged.extend(class_b[j:])

print(merged)
print("Same as sorted():", merged == sorted(class_a + class_b))
