# FOL to CNF Conversion

# Step 1: Eliminate implications and biconditionals
def eliminate(expr):
    if not isinstance(expr, tuple):
        return expr

    op = expr[0]
    args = [eliminate(x) for x in expr[1:]]

    if op == "implies":
        return ("or", ("not", args[0]), args[1])

    if op == "iff":
        a, b = args
        return ("and", ("or", ("not", a), b),
                       ("or", ("not", b), a))

    return (op, *args)


# Step 2: Move negations inwards
def move_not(expr):
    if not isinstance(expr, tuple):
        return expr

    op = expr[0]

    if op == "not":
        x = expr[1]

        if isinstance(x, tuple):

            if x[0] == "not":
                return move_not(x[1])

            if x[0] == "and":
                return ("or", move_not(("not", x[1])),
                              move_not(("not", x[2])))

            if x[0] == "or":
                return ("and", move_not(("not", x[1])),
                               move_not(("not", x[2])))

            if x[0] == "forall":
                return ("exists", x[1],
                        move_not(("not", x[2])))

            if x[0] == "exists":
                return ("forall", x[1],
                        move_not(("not", x[2])))

        return expr

    return (op, *[move_not(x) for x in expr[1:]])


# Step 3: Standardize variables apart
def standardize(expr, mapping):
    global count

    if not isinstance(expr, tuple):
        return mapping.get(expr, expr)

    if expr[0] in ("forall", "exists"):
        count += 1
        var = "?v" + str(count)

        mapping = mapping.copy()
        mapping[expr[1]] = var

        return (expr[0], var,
                standardize(expr[2], mapping))

    return (expr[0], *[standardize(x, mapping)
                       for x in expr[1:]])


# Apply substitutions
def substitute(expr, var, value):
    if expr == var:
        return value

    if isinstance(expr, tuple):
        return tuple(substitute(x, var, value)
                     for x in expr)

    return expr


# Step 4 and 5: Skolemization and drop quantifiers
def skolemize(expr, universals):
    global skolem_count

    if not isinstance(expr, tuple):
        return expr

    if expr[0] == "forall":
        return skolemize(expr[2],
                         universals + [expr[1]])

    if expr[0] == "exists":
        skolem_count += 1
        name = "S" + str(skolem_count)

        if universals:
            value = (name, *universals)
        else:
            value = name

        body = substitute(expr[2], expr[1], value)

        return skolemize(body, universals)

    return (expr[0], *[skolemize(x, universals)
                       for x in expr[1:]])


# Step 6: Distribute OR over AND
def distribute(a, b):

    if isinstance(a, tuple) and a[0] == "and":
        return ("and", distribute(a[1], b),
                       distribute(a[2], b))

    if isinstance(b, tuple) and b[0] == "and":
        return ("and", distribute(a, b[1]),
                       distribute(a, b[2]))

    return ("or", a, b)


def cnf(expr):
    if not isinstance(expr, tuple):
        return expr

    if expr[0] == "and":
        return ("and", cnf(expr[1]), cnf(expr[2]))

    if expr[0] == "or":
        return distribute(cnf(expr[1]), cnf(expr[2]))

    return expr


# Main FOL to CNF function
def fol_to_cnf(expr):
    global count, skolem_count

    count = 0
    skolem_count = 0

    expr = eliminate(expr)
    expr = move_not(expr)
    expr = standardize(expr, {})
    expr = skolemize(expr, [])
    expr = cnf(expr)

    return expr


# Main Program
expression = (
    "forall", "?x",
    ("implies",
        ("food", "?x"),
        ("likes", "John", "?x"))
)

print("Original FOL:", expression)
print("CNF:", fol_to_cnf(expression))