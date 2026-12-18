P1 = str(input(" donnez moi votre nom : ")) 
A1 = int(input('donnez moi votre age : '))
P2 = str(input(" donnez moi votre nom : "))
A2 = int(input('donnez moi votre age : ')) 
P3 = str(input(" donnez moi votre nom : ")) 
A3 = int(input('donnez moi votre age : '))
if A1>A2>A3:
    print("la personne la plus agé est :",P1)
elif A2>A1>A3:
    print("la personne la plus agé est :",P2)
else:
    print("la personne la plus agé est :",P3)
