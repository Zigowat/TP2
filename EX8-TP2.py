N1=int(input("donnez moi N1 : "))
N2=int(input("donnez moi N2 : "))
if N1>N2:
    N2= int(input("donnez moi N3 :"))
    if N1>N2:
        N2 = int(input("donnez moi N4 : ") )
        if N1>N2:
            print("N1 est le plus grand",N1)
        else:
            print("N4 est le plus grand ",N2)
    elif N1<N2:
        N1 = int(input("donnez moi N4 : "))
        if N1<N2:
            print("N3 est le plus grand",N2)
        else:
            print("N4 est le plus grand",N1)

elif N1<N2:
    N1 = int(input("donnez moi N3 : "))
    if N2>N1:
        N1 = int(input("donnez moi N4 : "))
        if N2>N1 :
            print("N2 la plus grand",N2)
        else:
            print('N4 le plus grand',N1)
    elif N2<N1:
        N2 = int(input("donnez moi N4:"))
        if N2<N1:
            print("N3 le plus grand ",N1)
        else:
            print("N4 le plus grand",N2)
        
