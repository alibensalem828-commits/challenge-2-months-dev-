###############################################
# Définition d'une classe Cellule :           #
# (structure de base de la liste chaînée)     #
# Chaque cellule contient                     #
# - Une valeur                                #
# - Un lien vers la cellule suivante (ou None #
# si c'est la dernière celulle de la liste    #
###############################################

class Cellule:
    def __init__(self, val, next):
        self.valeur = val
        self.suivante = next


#######################################
# Fonctions sur les listes chaînées : #
#######################################

# Calculer la longueur de la liste
# Version récursive :
def longueur_rec(liste):
    if liste is None:
        return 0
    else:
        return 1 + longueur_rec(liste.suivante)

# Calculer la longueur de la liste
# Version itérative :
def longueur(liste):
    longueur = 0
    while liste is not None:
        longueur += 1
        liste = liste.suivante
    return longueur

# Concaténer deux listes :
# Prend 2 listes en arguments et renvoie une
# 3ème liste contenant la concaténation des deux
# Les deux listes de départ ne sont pas modifiées
def concatener(liste_1, liste_2):
    if liste_1 is None:
        return liste_2
    else:
        return Cellule(liste_1.valeur, concatener(liste_1.suivante, liste_2))

# Renverser la liste (inverser l'ordre des éléments) :
def renverser(liste):
    liste_miroir = None
    while liste is not None:
        liste_miroir = Cellule(liste.valeur, liste_miroir)
        liste = liste.suivante
    return liste_miroir

# Renvoie le n-ième élément de la liste :
# Version récursive
def nieme_element(n, liste):
    if liste is None:
        # Déclencher une erreur et interrompre le programme :
        raise IndexError("Indice invalide")
    elif n == 0:
        return liste.valeur
    else:
        return nieme_element(n-1, liste.suivante)


#exo1
def listeN(n):
    liste=None
    while n >0:
        liste=Cellule(n,liste)
        n-=1
    return liste 
#exo2
def affiche_liste(liste):
    if liste is not None :
        print(liste.valeur,end='')
        affiche_liste(liste.suivante)
    print()
#exo2 while 
def affiche_liste(liste):
    while liste is not none :
        print (liste.valeur,end="")
        liste=liste.suivante
    print()




#######################################
# Exemples d'utilisation et tests :   #
#######################################

# Création d'une liste chaînée : 
ma_liste = Cellule(10, Cellule(11, Cellule(12, None))) # 10->11->12

# Accéder à la première valeur :
print(ma_liste.valeur) # Affiche : 10

# Accéder à la deuxième valeur :
print(ma_liste.suivante.valeur) # Affiche : 11

# Accéder à la troisième valeur :
print(ma_liste.suivante.suivante.valeur) # Affiche : 12

# Calcul de la longueur (récursuif) :
print(longueur_rec(ma_liste)) # Affiche : 3

# Calcul de la longueur (itératif) :
print(longueur(ma_liste)) # Affiche : 3

# n-ième élément de la liste (récursif) :
print(nieme_element(0, ma_liste)) # Affiche : 10

# n-ième élément de la liste (récursif) :
print(nieme_element(1, ma_liste)) # Affiche : 11

# n-ième élément de la liste (récursif) :
print(nieme_element(2, ma_liste)) # Affiche : 12

# n-ième élément de la liste (récursif) :
#print(nieme_element(3, ma_liste)) # IndexError: Indice invalide