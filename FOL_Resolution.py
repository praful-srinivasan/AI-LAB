def is_variable(x):
    return isinstance(x, str) and x.startswith("?")


def substitute(x, theta):
    if is_variable(x) and x in theta:
        return substitute(theta[x], theta)

    if isinstance(x, tuple):
        return tuple(substitute(a, theta) for a in x)

    return x


def unify(x, y, theta):
    x = substitute(x, theta)
    y = substitute(y, theta)

    if x == y:
        return theta

    if is_variable(x):
        theta[x] = y
        return theta

    if is_variable(y):
        theta[y] = x
        return theta

    if isinstance(x, tuple) and isinstance(y, tuple):
        if len(x) != len(y):
            return None

        for a, b in zip(x, y):
            theta = unify(a, b, theta)
            if theta is None:
                return None

        return theta

    return None


def resolve(c1, c2):
    resolvents = []

    for l1 in c1:
        for l2 in c2:

            if l1[0] != l2[0] and l1[1] == l2[1]:

                theta = unify(l1[2:], l2[2:], {})

                if theta is not None:
                    remaining = (c1 - {l1}) | (c2 - {l2})

                    new_clause = frozenset(
                        substitute(l, theta) for l in remaining
                    )

                    resolvents.append(new_clause)

    return resolvents


def resolution(KB, query):
    clauses = set(KB)

    negated_query = (not query[0],) + query[1:]
    clauses.add(frozenset([negated_query]))

    while True:
        new = set()
        clause_list = list(clauses)

        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):

                for r in resolve(clause_list[i], clause_list[j]):

                    if not r:
                        return True

                    new.add(r)

        if new.issubset(clauses):
            return False

        clauses.update(new)


# Knowledge Base in CNF
KB = [
    # John likes all kinds of food
    frozenset([
        (False, "food", "?x"),
        (True, "likes", "John", "?x")
    ]),

    # Apple and vegetables are food
    frozenset([(True, "food", "Apple")]),
    frozenset([(True, "food", "vegetables")]),

    # Anything anyone eats and is not killed is food
    frozenset([
        (False, "eats", "?y", "?z"),
        (True, "killed", "?y"),
        (True, "food", "?z")
    ]),

    # Anil eats peanuts and is alive
    frozenset([(True, "eats", "Anil", "Peanuts")]),
    frozenset([(True, "alive", "Anil")]),

    # Harry eats everything Anil eats
    frozenset([
        (False, "eats", "Anil", "?w"),
        (True, "eats", "Harry", "?w")
    ]),

    # Not killed implies alive
    frozenset([
        (True, "killed", "?g"),
        (True, "alive", "?g")
    ]),

    # Alive implies not killed
    frozenset([
        (False, "alive", "?k"),
        (False, "killed", "?k")
    ])
]

# Query: John likes peanuts
query = (True, "likes", "John", "Peanuts")

print("RESOLUTION ALGORITHM")

if resolution(KB, query):
    print("Query is proved: John likes peanuts")
else:
    print("Query cannot be proved")