import sys

MIN_LOOP = 3  # минимальный размер шпильки
PAIRS = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G")}


def can_pair(a, b):
    return (a, b) in PAIRS


def nussinov(seq):
    """Возвращает список пар (i, j) с индексацией с 1."""
    n = len(seq)
    if n == 0:
        return []
    # S[i][j] - максимум пар в подстроке seq[i..j]
    S = [[0] * n for _ in range(n)]
    for length in range(MIN_LOOP + 2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            best = max(S[i + 1][j], S[i][j - 1])
            if can_pair(seq[i], seq[j]):
                best = max(best, S[i + 1][j - 1] + 1)
            for k in range(i + 1, j):
                best = max(best, S[i][k] + S[k + 1][j])
            S[i][j] = best

    # восстановление структуры
    pairs = []
    stack = [(0, n - 1)]
    while stack:
        i, j = stack.pop()
        if j - i <= MIN_LOOP:
            continue
        if S[i][j] == S[i + 1][j]:
            stack.append((i + 1, j))
        elif S[i][j] == S[i][j - 1]:
            stack.append((i, j - 1))
        elif can_pair(seq[i], seq[j]) and S[i][j] == S[i + 1][j - 1] + 1:
            pairs.append((i + 1, j + 1))
            stack.append((i + 1, j - 1))
        else:
            for k in range(i + 1, j):
                if S[i][j] == S[i][k] + S[k + 1][j]:
                    stack.append((k + 1, j))
                    stack.append((i, k))
                    break
    return sorted(pairs)


def main():
    seq = (sys.stdin.readline() if len(sys.argv) < 2 else sys.argv[1]).strip().upper().replace("T", "U")
    print(" ".join(f"{i} {j}" for i, j in nussinov(seq)))


if __name__ == "__main__":
    main()