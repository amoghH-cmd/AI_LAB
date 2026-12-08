def eliminate(expr):

    if isinstance(expr, str):
        return expr

    op = expr[0]

    if op == "implies":
        return (
            "or",
            ("not", eliminate(expr[1])),
            eliminate(expr[2])
        )

    if op == "iff":
        a = eliminate(expr[1])
        b = eliminate(expr[2])

        return (
            "and",
            ("or", ("not", a), b),
            ("or", ("not", b), a)
        )

    return (op,) + tuple(eliminate(x) for x in expr[1:])


def move_negation(expr):

    if isinstance(expr, str):
        return expr

    op = expr[0]

    if op == "not":
        inner = expr[1]

        if isinstance(inner, str):
            return expr

        if inner[0] == "not":
            return move_negation(inner[1])

        if inner[0] == "and":
            return ("or",) + tuple(
                move_negation(("not", x)) for x in inner[1:]
            )

        if inner[0] == "or":
            return ("and",) + tuple(
                move_negation(("not", x)) for x in inner[1:]
            )

    return (op,) + tuple(
        move_negation(x) for x in expr[1:]
    )


def to_cnf(expr):

    if isinstance(expr, str):
        return [[expr]]

    op = expr[0]

    if op == "not":
        return [["~" + expr[1]]]

    if op == "and":
        clauses = []

        for item in expr[1:]:
            clauses.extend(to_cnf(item))

        return clauses

    if op == "or":
        clauses = [[]]

        for item in expr[1:]:
            current = to_cnf(item)

            clauses = [
                a + b
                for a in clauses
                for b in current
            ]

        return clauses


def convert(expr):

    expr = eliminate(expr)
    expr = move_negation(expr)
    clauses = to_cnf(expr)

    for i, clause in enumerate(clauses, 1):
        print("C" + str(i) + ":", " OR ".join(clause))


print("STATEMENT 1")

statement1 = (
    "implies",
    (
        "and",
        "Employee(x)",
        "Project(y)",
        "Assigned(x,y)"
    ),
    (
        "and",
        "Manager(f(x,y))",
        "Supervises(f(x,y),x)"
    )
)

convert(statement1)


print("\nSTATEMENT 2")

statement2 = (
    "implies",
    (
        "and",
        "Employee(x)",
        "Project(y)",
        "Assigned(x,y)",
        "Manager(z)",
        "Supervises(z,x)"
    ),
    (
        "and",
        "Resource(g(x,y,z))",
        "Allocates(z,y,g(x,y,z))"
    )
)

convert(statement2)


print("\nSTATEMENT 3")

statement3 = (
    "implies",
    "Student(x)",
    (
        "iff",
        "Eligible(x)",
        (
            "and",
            "CompletedMandatoryCourses(x)",
            ("not", "DisciplinaryRecord(x)")
        )
    )
)

convert(statement3)