def getSizeOfLastChar(data):
    if not data:
        return 0
    n = len(data)
    if n == 1:
        return 1
    if data[-1] >= 128:
        return 2
    count = 0
    i = n - 2
    while i >= 0 and data[i] >= 128:
        count += 1
        i -= 1
    return 1 if count % 2 == 0 else 2

print(getSizeOfLastChar([1, 200, 200, 126]))
print(getSizeOfLastChar([1, 3, 200, 200, 200, 200]))

"""
A: 0-127, B: 128-255
three cases: A, BA, BB
if last number is B, return 2
ABABABBBBA -> 4 -> return 1
ABBBBBA -> 5 -> return 2
AAAAAA -> 0 -> return 1
BBBBBA -> 5 -> return 2
"""