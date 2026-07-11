
gagne = int(input("combien de match a gagné ton équipe ?"))
nul = int(input("combien de matchs nuls a fait ton équipe ?"))
defaite = int(input("combien de fois ton équipe a perdu ?"))
game = gagne + nul + defaite
print("ton équipe a joué", game, "match")
pour = round((gagne / game) * 100, 1)
print("ton équipe a gagné", pour, "pourcent ses matchs")
if pour >= 55:
    print("ton équipe est forte, bien joué")
else:
    print("ton équipe est nul")

