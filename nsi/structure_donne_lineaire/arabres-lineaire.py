class Noeud :
    def __init__(self, g, v, d):
        self.gauche = g
        self.valeur = v
        self.droit = d


'''Z=Noeud(None,'Z',None),
H=Noeud(None,"H",None),
N=Noeud(None,"N",H)
E=Noeud(None,"E",Z)
U=Noeud(E,'u',N)'''
arbre-1=Noeud(Noeud(None,'E',Noeud(None,'Z',None)),'U',Noeud(None,"N",Noeud(None,"H",None)))

GAUCHE
def  taille_arbre(arbre):
    if arbre is None:
        return 0
    else:
        #donc on vas prendre le bas et regarde ya quoi comme sous arbre et puis on vas fin regarde tu prend le bah c 1 ya pas de sou donc tu regarde celui davans et tu calcule les sous des sous bas  


