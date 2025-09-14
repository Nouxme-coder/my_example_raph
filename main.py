def salaire_mensuel(salaire_annuel):
    salaire_annuel = int(salaire_annuel)
    a = (salaire_annuel/12)
    return a

def salaire_hebdomadaire(salaire_mensuel):
    salaire_mensuel=int(salaire_mensuel)
    return (salaire_mensuel/4)

def salaire_horaire(salaire_hebdomadaire, heures_travaillees):
    salaire_hebdomadaire=int(salaire_hebdomadaire)
    heures_travaillees=int(heures_travaillees)
    return (salaire_hebdomadaire/heures_travaillees)

salaire_annuel = input("Quel est votre salaire annuel ?")
heures_travaillees = input("Combien d'heures salopes")
sa = salaire_mensuel(salaire_annuel)
she = salaire_hebdomadaire(sa)
sho = salaire_horaire(she, heures_travaillees)

print (sho)