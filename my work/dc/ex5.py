etudiants={
    "E01":{"nom":"ben ali ","prenom":"sami","age":20,"notes":{"math":14,"info":16,"physique":11}},
    "E02":{"nom":"trabelsi","prenom":"leila","age":19,"notes":{"math":9,"info":12,"physique":8}},
    "E03":{ "nom":"gharbi","prenom":"karim","age":21,"notes":{"math":17,"info":18,"physique":15}},
    "E04":{"nom":"jlassi","prenom":"nour","age":20,"notes":{"math":10,"info":7,"physique":13}},
}
print(f"{etudiants["E03"]["prenom"]} {etudiants["E03"]["nom"]} note de info est  {etudiants['E03']["notes"]["info"]}")
for etud in etudiants.items() :
    s=0
    for note in etud[1]["notes"].values():
        s=s+note
    m=s/len(etud[1]["notes"]) 
    etud[1]["moyenne"]=m
meill=0
for etud in etudiants.items() :
     if meill<etud[1]["notes"]["math"]:
         meill=etud[1]["notes"]["math"]
         nom=etud[1]["nom"]
print(f" le etuduiant {nom} meilleure note de math {meill}")
etudiants["E05"]={"nom":"mejri","prenom":"ines","age":22,"notes":{"math":13,"info":15,"physique":12}}
etudiants["E02"]["notes"]["physique"]=10
print(etudiants["E02"])
matieres=["math","info","physique"]
for mat in matieres:
    s=0
    for etud in etudiants.items():
        s=s+etud[1]["notes"][mat]  
    m=s/len(etudiants)
    print(f" moyenne de {mat} est {m}")

