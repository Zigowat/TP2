A = int(input("donnez moi la valeur de A : "))
B = int(input("donnez moi la valeur de B :"))
if A > 0 and B > 0 :
    s = A % B 
    if  s == 0 : 
     print("A est divisible par B")
    else:
       print("A n'est pas divisible par B")
else:
   print("donner moi A > 0 et B > 0")
