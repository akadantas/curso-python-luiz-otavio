#exercicios while aninhados


repete1 = 1
repete2 = 1
repetiçao = 0

while repete1 <= 3:
    print(repete1)
    repete1 += 1
    repetiçao += 1
    if repetiçao == 3:
        pass
    while repete2 <= 3:
        print(repete2)
        repete2 += 1