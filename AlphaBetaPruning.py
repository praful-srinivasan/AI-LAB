# Implementation of Alpha-Beta Pruning

def alpha_beta(depth, index, maximizing, alpha, beta):

    # Terminal condition
    if depth == 3:
        visited.append(index)
        return values[index]

    # MAX player
    if maximizing:

        best = float("-inf")

        for i in range(2):

            val = alpha_beta(depth + 1, index * 2 + i,
                             False, alpha, beta)

            best = max(best, val)
            alpha = max(alpha, best)

            if alpha >= beta:
                break

        return best

    # MIN player
    else:

        best = float("inf")

        for i in range(2):

            val = alpha_beta(depth + 1, index * 2 + i,
                             True, alpha, beta)

            best = min(best, val)
            beta = min(beta, best)

            if alpha >= beta:
                break

        return best


# Main Program
values = [10, 9, 14, 18, 5, 4, 50, 3]

visited = []

result = alpha_beta(0, 0, True,
                    float("-inf"), float("inf"))

print("Optimal Value:", result)

print("Visited Nodes:",
      [values[i] for i in visited])

print("Pruned Nodes:",
      [values[i] for i in range(len(values))
       if i not in visited])