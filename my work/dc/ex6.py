commandes=[{"id":1,"client":"amel","articles":[("claviers",2,45.0),("souris",1,20.0)],"tags":{"urgent","cadeau"}},
           {"id":2,"client":"bilel","articles":[("ecran",1,300.0)],"tags":{"urgent"}},
           {"id":3,"client":"amel","articles":[("cable",5,5.0),("claviers",1,45.0)],"tags":set()},
           {"id":4,"client":"chiraz","articles":[("souris",3,20.0),("ecran",1,300.0)],"tags":{"cadeau","fragile"}},
           ]
totaux={}
for comd in commandes:
    s=0
    for art in comd["articles"]:
        nbr=art[1]
        prix=art[2]
        s=s+(nbr*prix)
        totaux[comd["id"]]=s
print(totaux)
depenses={}
for comd in commandes:
    client=comd["client"]
    if client not in depenses:
        depenses[client]=totaux[comd["id"]]
    else:
        depenses[client]=depenses[client]+totaux[comd["id"]]

print(depenses)
nomart=set()
for comd in commandes:
    for art in comd["articles"]:
        if art[0] not in nomart :
            nomart.add(art[0])
print (nomart)
quantite={}
for art in nomart:
    nbr=0
    for comd in commandes:
        for arti in comd["articles"]:
            if art==arti[0]:
                nbr=nbr+arti[1]
    quantite[art]=nbr
print(quantite)
tagess=set()
tagesid=[]
for comd in commandes:
    for tag in comd["tags"]:
        if tag not in tagess:
            tagess.add(tag)
        if tag=="urgent" :
            tagesid.append(comd["id"])
print(tagesid)
print(tagess)
maxmontant=0
for mt in depenses.items():
    if maxmontant<mt[1]:
        maxmontant=mt[1]
        nom=mt[0]
print(f"le plus depense {nom} : {maxmontant}")

    