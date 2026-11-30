class Pokemon:
    def __init__(self,nom_pokemon,type_pokemon,evolution_pokemon,):
        self.nom= nom_pokemon
        self.type=type_pokemon
        self.pv=25
        self.evolution=evolution_pokemon

    def parle(self):
        print(self.nom,end=' !' )


    


    
florizarre= Pokemon('Florizarre','Plante',None)
dracaufeu= Pokemon('Dracaufeu','feu',None)
tortank= Pokemon('Tortank','Eau' ,None)








herbizarre = Pokemon("Herbizarre", "Plante", florizarre)
reptincel = Pokemon("Reptincel", "Feu", dracaufeu)
carabaffe = Pokemon("Carabaffe", "Eau", tortank)


bulbizarre = Pokemon("Bulbizarre", "Plante", herbizarre)
salameche = Pokemon("Salamèche", "Feu", reptincel)
carapuce = Pokemon("Carapuce", "Eau", carabaffe)
salameche.parle()
carapuce.parle()
bulbizarre.parle()