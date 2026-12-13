chess = {"ann", "tom", "eva", "ivo"}
music = {"tom", "eva", "kim", "sam"}
print(sorted(chess | music))
print(sorted(chess & music))
print(sorted(chess - music))
print(sorted(chess ^ music))
