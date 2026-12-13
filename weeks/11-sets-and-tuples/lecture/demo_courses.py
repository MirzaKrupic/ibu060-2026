def compare_courses(a, b):
    first = set(a)
    second = set(b)
    return len(first & second), len(first - second), len(second - first)


a = ["ana", "bo", "cy"]
b = ["bo", "cy", "dan", "eli"]
print(compare_courses(a, b))
print(compare_courses(["ana"], ["ana"]))
print(compare_courses([], ["dan"]))
