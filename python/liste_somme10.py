'''def somme_10_entier(liste):
    val=None
    for n in liste:
        for i in range(len(liste)):
            for j in liste:
                for y in liste[n+1]:
                    if j+y<=10 :
                        val+=j+y  
    return val
print(somme_10_entier([3,4,5,6,2,3,2,-5]))
'''

def pgcd(a,b):
    for k in range(b):
        if a%k==0:
            
            return k 
print(pgcd(300,4))