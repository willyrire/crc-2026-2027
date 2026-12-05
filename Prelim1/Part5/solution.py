dough = [
                ["P", "P", "P", "P"],
                ["P", "C", "C", "P"],
                ["C", "P", "C", "P"],
                ["P", "C", "C", "C"],
            ]
size = 2

# Nombre de cookies en x et en y, en théorie x_lenght = y_lenght
x_lenght = int(len(dough[0]))
y_lenght = int(len(dough))
number_of_cookies = (x_lenght//size) * (y_lenght//size)

# Bitmask de 0
cookies = 0

# Puisque qu'il s'Agit d'une matrice
# Il est possible de trouver la position du biscuit
# Source d'inspiration pour trouver la solution' : https://en.wikipedia.org/wiki/Row-_and_column-major_order
# Si Nous assumons que chaque partie du tableau est un Bloc avec une position x et y
# Nous devons trouver une formule qui nous donne la position de ce bloc en fonction des coordonnées
# Donc une formule B(x,y) = Quelque chose.
# Puisque toute la pâte sera utilisé, nous assumerons que la taille du biscuit est de k où k = size
# La longueur total de la rangée sera représenté par N = x_lenght
# Avec ces informations, il est possible d'Affirmer que nous seront
# en présence d'une matrice de taille
matrice_size = x_lenght // size

# Du moment qu'il y a au moins 1 biscuit, on est en business
# Ça devient donc un problème binaire :
# 0 = Pas de biscuit
# 1 = A un biscuit
# Il est donc plus favorable d'utiliser un bitmask et de simplement compter
# combien de biscuits n'ont pas de chocolats

for y, bande in enumerate(dough):
    for x, ingredient in enumerate(bande):
        i = x//size
        j = y//size
        position = matrice_size*i + j
        # Mettre à 1 
        if "C" == ingredient:
            # On met comme quoi le biscuit possède un chocolat
            # dans le bitmask
            cookies |= 1 << position

# Si les emplacements totaux = emplacements occupés + emplacements vides
# emplacements vides = emplacements totaux - emplacements occupés
answer = number_of_cookies - cookies.bit_count()
print(answer)