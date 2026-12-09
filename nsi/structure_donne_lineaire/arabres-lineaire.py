class Noeud :
    def __init__(self, g, v, d):
        self.gauche = g
        self.valeur = v
        self.droite = d


'''Z=Noeud(None,'Z',None),
H=Noeud(None,"H",None),
N=Noeud(None,"N",H)
E=Noeud(None,"E",Z)
U=Noeud(E,'u',N)'''
arbre_1=Noeud(Noeud(None,'E',Noeud(None,'Z',None)),'U',Noeud(None,"N",Noeud(None,"H",None)))


def  taille_arbre(arbre):
    if arbre is None:
        return 0
    else:
        return 1+taille_arbre(arbre.gauche)+taille_arbre(arbre.droite)
        
        #donc on vastail prendre le bas et regarde ya quoi comme sous arbre et puis on vas fin regarde tu prend le bah c 1 ya pas de sou donc tu regarde celui davans et tu calcule les sous des sous bas  

def hauteur_arbre(arbre_binaire):
    if arbre_binaire is None:
        return 0
    else:
        return 1 + max(hauteur_arbre(arbre_binaire.gauche),hauteur_arbre(arbre_binaire.droite))

def  nb_feuilles(arbres):
    if arbres is None:
        return 0
    elif arbres.gauche is None and arbres.droite is None:
        return 1
    else:
        return nb_feuilles(arbres.gauche)+ nb_feuilles(arbres.droite)

def liste_valeurs_arbre(arbres):
    if arbres is None:
        return 0
    else:
        print(arbres.valeur)
        liste_valeurs_arbre(arbres.gauche)
        liste_valeurs_arbre(arbres.droite)
#a faire et ne pas oublier la methode eq 
def contient(arbres,x):
    if arbres is None:
        return False
    elif arbres.valeur == x :
        return True 
    else:
        return contient(arbres.gauche) or contient(arbres.droite,x)
def _peigne_gauche(taille):
    
#peigne 
#teste
print(taille_arbre(arbre_1))
print(hauteur_arbre(None))
print(hauteur_arbre(arbre_1))
print(nb_feuilles(arbre_1))
print(liste_valeurs_arbre(arbre_1))

