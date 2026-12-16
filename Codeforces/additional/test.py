import sys, random, subprocess
from collections import deque

EXE = "./a.out"


def brute(a):
    """BFS over every reachable array, return the max sum."""
    n = len(a)
    start = tuple(a)
    seen = {start}
    dq = deque([start])
    best = sum(start)
    while dq:
        cur = dq.popleft()
        for i in range(n - 1):
            nxt = list(cur)
            nxt[i], nxt[i + 1] = -cur[i + 1], -cur[i]
            nxt = tuple(nxt)
            if nxt not in seen:
                seen.add(nxt)
                best = max(best, sum(nxt))
                dq.append(nxt)
    return best


def gen():
    max_v = random.choice([1, 3, 10, 10**9])
    t = random.randint(1, 5)
    return [
        [random.randint(-max_v, max_v) for _ in range(random.randint(1, 7))]
        for _ in range(t)
    ]


def to_input(tests):
    lines = [str(len(tests))]
    for a in tests:
        lines.append(str(len(a)))
        lines.append(" ".join(map(str, a)))
    return ("\n".join(lines) + "\n").encode()


def main():
    iters = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    for it in range(1, iters + 1):
        tests = gen()
        inp = to_input(tests)
        expected = [brute(a) for a in tests]

        try:
            res = subprocess.run([EXE], input=inp, capture_output=True, timeout=5)
        except subprocess.TimeoutExpired:
            print(f"TIME LIMIT on iteration {it}")
            print(inp.decode())
            sys.exit(1)

        if res.returncode != 0:
            print(f"RUNTIME ERROR on iteration {it}")
            print(inp.decode())
            print(res.stderr.decode())
            sys.exit(1)

        try:
            got = list(map(int, res.stdout.split()))
        except ValueError:
            print(f"BAD OUTPUT FORMAT on iteration {it}")
            print(inp.decode())
            print(res.stdout.decode(errors="replace"))
            sys.exit(1)

        if got != expected:
            print(f"WRONG ANSWER on iteration {it}")
            print("Input:\n" + inp.decode())
            print("Expected:", expected)
            print("Got:     ", got)
            sys.exit(1)

        if it % 100 == 0:
            print(f"{it} tests passed")

    print("All tests passed")


main()
