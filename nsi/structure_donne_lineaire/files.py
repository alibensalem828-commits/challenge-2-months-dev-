class Produit:
    def __init__(self, code_barre, designation, prix, categorie):
        self.code_barre = code_barre
        self.designation = designation
        self.prix = prix
        self.categorie = categorie
    
    def __str__(self):
        return self.designation + " (" + str(self.code_barre) + ")"

# Implémentation d'une file grâce à une liste-tableau Python
# Version POO (avec une classe)
class File:
    def __init__(self):
        self.data = []

    def est_vide(self):
        return len(self.data) == 0

    def enfiler(self, element):
        self.data.insert(0, element)

    def defiler(self):
        return self.data.pop()
    def __str__(self):
            text = "["
            for i in range(len(self.data)):
                text += str(self.data[i])
                if(i != len(self.data) -1):
                    text += ", "
            text += "]"
            return text
    
def transferer_panier(panier_1,panier_2):
    while not panier_1.est_vide():
        element=panier_1.defiler()
        panier_2.enfiler(element)
    return panier_2

def prix_total(panier):
    temp=File()
    total=0
    while not panier.est_vide():
        
    

cafe=Produit(31002,'cafe',2.50,'alimentaire')
lessive=Produit(85046,'lessive',12.00,'produits menagers')
sucre=Produit(66715,'sucre',1.20,'alimentaire'
liquide_vaiselle=(11970,'liquide_vaiselle',1.70,"produits menagers")

panier_1=File()
panier_2=File()

panier_1.enfiler(cafe)
panier_1.enfiler(lessive)
panier_1.enfiler(sucre)
panier_1.enfiler(liquide_vaiselle)
print(panier_1)
resultat=transferer_panier(panier_1,panier_2)
print(resultat)
print(panier_1)
print(panier_2)