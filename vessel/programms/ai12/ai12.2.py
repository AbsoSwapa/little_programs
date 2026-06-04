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
        skob = [FromTo[FromTo.index("or") - 1], "or", FromTo[FromTo.index("or") + 1]]
    if "and" in FromTo:
        skob = [FromTo[FromTo.index("or") - 1], "and", FromTo[FromTo.index("or") + 1]]
    return skob

def finNo():
    if F[F.index("not") + 1] == "(":
        skobochka = finSkob()
        skobochka = skobochka[0] + skobochka[1] + skobochka[2]
        No = not skobochka
    else:
        for i in F[F.index("not") + 1:len(F)]:
            if i == "X":
                F[F.index(i)] = X
            if i == "Y":
                F[F.index(i)] = Y
            if i == "Z":
                F[F.index(i)] = Z
        No = not F[F.index("not") + 1]
    return No

for X in 0, 1:
    for Y in 0, 1:
        for Z in 0, 1:
            F = "( X or Y ) and not Z"
            F = F.split()

            for _ in range(len(F)):

                if "X" in F:
                    F[F.index("X")] = X
                if "Y" in F:
                    F[F.index("Y")] = Y
                if "Z" in F:
                    F[F.index("Z")] = Z

                if "(" in F:
                    skobka = finSkob()
                    if skobka[1] == "or":
                        skobka = skobka[0] or skobka[2]
                    if skobka[1] == "and":
                        skobka = skobka[0] and skobka[2]
                    F[F.index("(")+1:F.index(")")] = skobka

                if "not" in F:
                    No = finNo()
                    F[F.index("not"):F.index("not")+5] = No

            F = " ".join(F)
            print(X, "|", Y, "|", Z, "|", int(F))
