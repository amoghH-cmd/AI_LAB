def negate(literal):
    if literal.startswith("~"):
        return literal[1:]
    return "~" + literal


def resolve(c1, c2):
    result = []

    for literal in sorted(c1):
        opposite = negate(literal)

        if opposite in c2:
            clause = (c1 - {literal}) | (c2 - {opposite})

            if not any(negate(x) in clause for x in clause):
                result.append(clause)

    return result


def display(clause):
    if not clause:
        return "EMPTY"
    return " OR ".join(sorted(clause))


def resolution(clauses, goal):
    clauses = [set(c) for c in clauses]
    clauses.append({negate(goal)})

    print("Initial Clauses:")

    for clause in clauses:
        print(display(clause))

    while True:
        new = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                results = resolve(clauses[i], clauses[j])

                for clause in results:

                    if clause not in clauses and clause not in new:

                        print(
                            display(clauses[i]), "+",
                            display(clauses[j]), "=>",
                            display(clause)
                        )

                        if not clause:
                            return True

                        new.append(clause)

        if not new:
            return False

        clauses.extend(new)


clauses = [
    {"~V", "S"},
    {"~S", "~O", "A"},
    {"~A", "T"},
    {"V"},
    {"O"}
]

goal = "T"

if resolution(clauses, goal):
    print("\nGoal Proved")
    print("Transaction can be performed")
else:
    print("\nGoal Cannot Be Proved")