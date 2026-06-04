head = "X | Y | Z | F"

print(head)

def finSkob():
    FromTo = F[F.index("(")+1:F.index(")")]
    for i in FromTo:
        if i == "X":
            FromTo[FromTo.index(i)] = X
        if i == "Y":
            FromTo[FromTo.index(i)] = Y
        if i == "Z":
            FromTo[FromTo.index(i)] = Z

    if "or" in FromTo:
        skob = FromTo[FromTo.index("or") - 1] or FromTo[FromTo.index("or") + 1]
    if "and" in FromTo:
        skob = FromTo[FromTo.index("or") - 1] and FromTo[FromTo.index("or") + 1]
    return skob

for X in 0, 1:
    for Y in 0, 1:
        for Z in 0, 1:
            F = "( X or Y ) and not Z"
            F = F.split()

            if "(" in F:
                skobka = finSkob()

            if "not" in F:
                if F[F.index("not")+1] == "(":
                    skobochka = finSkob()
                    No = not skobochka
                else:
                    for i in F[F.index("not")+1:len(F)]:
                        if i == "X":
                            F[F.index(i)] = X
                        if i == "Y":
                            F[F.index(i)] = Y
                        if i == "Z":
                            F[F.index(i)] = Z
                    No = not F[F.index("not")+1]

            F = skobka and No
            print(X, "|", Y, "|", Z, "|", int(F))
