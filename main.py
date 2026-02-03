from collections import defaultdict
import random


def read_frags(path):
    frags = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s:
                frags.append(s)
    return frags


def assemble(frags, chain_idx):
    if not chain_idx:
        return ""
    res = frags[chain_idx[0]]
    for i in chain_idx[1:]:
        res += frags[i][2:] 
    return res


def build_next_map(frags):
    head = [s[:2] for s in frags]
    next_map = defaultdict(list)
    for i, h in enumerate(head):
        next_map[h].append(i)
    return next_map


def greedy_once(frags, next_map, start_idx, rnd):
    used = [False] * len(frags)
    chain = [start_idx]
    used[start_idx] = True

    cur = start_idx
    while True:
        need = frags[cur][-2:] 
        candidates = [i for i in next_map.get(need, []) if not used[i]]
        if not candidates:
            break

        nxt = rnd.choice(candidates)
        used[nxt] = True
        chain.append(nxt)
        cur = nxt

    return chain


def solve(frags, tries=1000, seed=800):
    rnd = random.Random(seed)
    next_map = build_next_map(frags)

    best = []
    for _ in range(tries):
        start = rnd.randrange(len(frags))
        chain = greedy_once(frags, next_map, start, rnd)
        if len(chain) > len(best):
            best = chain

    return assemble(frags, best), [frags[i] for i in best]


def find_best_seed_two_phase(
    frags,
    seed_from=1,
    seed_to=1000,
    tries_screen=5000,
    tries_final=300000
):
    best_seed = seed_from
    best_len = -1

    for seed in range(seed_from, seed_to + 1):
        _, chain = solve(frags, tries=tries_screen, seed=seed)
        L = len(chain)
        if L > best_len:
            best_len = L
            best_seed = seed

    result, chain = solve(frags, tries=tries_final, seed=best_seed)
    return best_seed, result, chain


def main():
    frags = read_frags("source.txt")

    best_seed, result, chain = find_best_seed_two_phase(
        frags,
        seed_from=1,
        seed_to=2000,
        tries_screen=1000,
        tries_final=100000
    )

    print("Фрагментів у файлі:", len(frags))
    print("Використано фрагментів:", len(chain))
    print("Перші 10 фрагментів ланцюга:", chain[:10])
    print("Довжина результату (цифр):", len(result))
    print("Результат ", result)


if __name__ == "__main__":
    main()
