a = 0
b = 1
valorTemporario = 0


for i in range(300):
    print(a, end = ", ")
    valorTemporario = a
    a = b
    b = valorTemporario + b
