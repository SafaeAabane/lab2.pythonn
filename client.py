from compte_bancaire import CompteBancaire

class Client:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = []

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def afficher(self):
        print(f"Client : {self.nom}")
        for i, c in enumerate(self.comptes, 1):
            print(f"  Compte {i} : {c.get_solde()}€")