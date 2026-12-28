class Couche:
    def __init__(self, nom, epaisseur, conductivite):
        self.nom = nom
        self.epaisseur = epaisseur        # en metres
        self.conductivite = conductivite  # en W/(m.C)

    @property
    def epaisseur(self):
        return self._epaisseur

    @epaisseur.setter
    def epaisseur(self, val):
        if val <= 0:
            raise ValueError("L'epaisseur doit etre positive")
        self._epaisseur = val

    def resistance(self):
        return self.epaisseur / self.conductivite

    def __str__(self):
        return f"{self.nom} : e = {self.epaisseur*100:.0f} cm, k = {self.conductivite} W/m.C"


# Donnees de l'exercice 4 - Cas (a)
T1 = 1100.0
T3 = 20.0

mur = [
    Couche("Briques refractaires", 0.10, 1.0),
    Couche("Isolant", 0.02, 0.1)
  ]

# Calcul de la resistance totale
R_tot = 0
for c in mur:
    print(c)
    R_tot = R_tot + c.resistance()

# Calcul du flux thermique q
q = (T1 - T3) / R_tot
print(f"\nResistance totale = {R_tot:.2f} m2.C/W")
print(f"Flux thermique q = {q:.2f} W/m2")

# Calcul de la temperature d'interface T2
T2 = T1 - q * mur[0].resistance()
print(f"T1 = {T1:.2f} C")
print(f"T2 = {T2:.2f} C")
print(f"T3 = {T3:.2f} C")
