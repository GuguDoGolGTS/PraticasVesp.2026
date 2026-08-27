
linhas = int(input("Digite o numero de linhas :"))

for i in range(linhas):
    if i == 0:
        for j in range(linhas-1):
            print("*", end="")
        print("*")
        continue
    if i == (linhas -1):
        for k in range(linhas-1):
            print("*", end="")
        print("*")    
        continue
        
    l = "*"
    for g in range(linhas-2):
        l = l + " "
    l = l+"*"
    print(l)