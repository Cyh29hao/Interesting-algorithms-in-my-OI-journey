"""Compile and test the three standalone programs against small independent oracles.
Run from any directory with Python 3 and g++ installed; no original C++ is modified.
"""
from collections import Counter, deque
from pathlib import Path
import random
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
RNG = random.Random(20261230)
CASES = 40


def execute(binary, data):
    result = subprocess.run([str(binary)], input=data, text=True, capture_output=True,
                            timeout=5, check=True)
    return [int(x) for x in result.stdout.split()]


def mo(binary):
    for _ in range(CASES):
        n = RNG.randint(1, 30)
        a = [RNG.randint(1, 8) for _ in range(n)]
        pairs = [sorted((RNG.randint(1, n), RNG.randint(1, n))) for _ in range(24)]
        expected = [sum(c*c for c in Counter(a[l-1:r]).values()) for l, r in pairs]
        data = f"{n} {len(pairs)} 8\n" + " ".join(map(str, a)) + "\n"
        data += "".join(f"{l} {r}\n" for l,r in pairs)
        assert execute(binary, data) == expected, (data, expected)


def flow(binary):
    for _ in range(CASES):
        n = RNG.randint(2, 9)
        edges = [(RNG.randint(1,n), RNG.randint(1,n), RNG.randint(0,20))
                 for _ in range(RNG.randint(1,35))]
        # Max-flow/min-cut: enumerate all cuts containing 1 but not n.
        expected = min(sum(c for u,v,c in edges if u in side and v not in side)
                       for mask in range(1 << (n-2))
                       for side in [{1} | {i+2 for i in range(n-2) if mask >> i & 1}])
        data = f"{n} {len(edges)} 1 {n}\n" + "".join(f"{u} {v} {c}\n" for u,v,c in edges)
        assert execute(binary, data) == [expected], (data, expected)


def hld(binary):
    for _ in range(CASES):
        n = RNG.randint(2, 24)
        root = RNG.randint(1,n)
        mod = RNG.randint(2,997)
        edges = [(v,RNG.randint(1,v-1)) for v in range(2,n+1)]
        adj = [[] for _ in range(n+1)]
        for a,b in edges:
            adj[a].append(b); adj[b].append(a)
        parent = [0]*(n+1); parent[root] = -1
        q=deque([root])
        while q:
            u=q.popleft()
            for v in adj[u]:
                if parent[v] == 0:
                    parent[v]=u; q.append(v)
        def ancestors(u):
            result = []
            while u != -1:
                result.append(u); u=parent[u]
            return result
        def path(u,v):
            x,y=ancestors(u),ancestors(v); common=next(i for i in x if i in y)
            return x[:x.index(common)+1]+y[:y.index(common)][::-1]
        def subtree(u): return [v for v in range(1,n+1) if u in ancestors(v)]
        values=[0]+[RNG.randint(0,mod-1) for _ in range(n)]
        init=values[:]; ops=[]; expected=[]
        for j in range(48):
            op=1+j%4; u,v=RNG.randint(1,n),RNG.randint(1,n); z=RNG.randint(0,2*mod)
            affected=path(u,v) if op in (1,2) else subtree(u)
            if op==1: ops.append(f"1 {u} {v} {z}")
            if op==2: ops.append(f"2 {u} {v}")
            if op==3: ops.append(f"3 {u} {z}")
            if op==4: ops.append(f"4 {u}")
            if op in (1,3):
                for w in affected: values[w]=(values[w]+z)%mod
            else: expected.append(sum(values[w] for w in affected)%mod)
        data=f"{n} {len(ops)} {root} {mod}\n"+" ".join(map(str,init[1:]))+"\n"
        data+="".join(f"{a} {b}\n" for a,b in edges)+"\n".join(ops)+"\n"
        assert execute(binary,data)==expected,(data,expected)


def main():
    with tempfile.TemporaryDirectory(prefix="oi-verify-") as tmp:
        for source, oracle in [("modui.cpp",mo),("wangluoliu.cpp",flow),("shulianpoufen.cpp",hld)]:
            binary=Path(tmp)/source.replace(".cpp","")
            subprocess.run(["g++","-std=c++17","-O2",str(ROOT/source),"-o",str(binary)],check=True)
            oracle(binary)
            print(f"{source}: {CASES} small deterministic regression cases passed")
    print("Historical 9.24(Summary).cpp is excluded: it is a collection of incomplete draft templates.")


if __name__ == "__main__":
    main()
