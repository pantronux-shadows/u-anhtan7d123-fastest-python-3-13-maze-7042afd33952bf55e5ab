import os

# Padded-grid level BFS.
# Revision 2: merged wall/visited flags into one bytearray, mark E's
# discovery with one per-level check instead of a per-neighbour compare,
# and keep the padded byte grid to avoid any boundary branches.

_table = bytes(1 if i == 35 else 0 for i in range(256))


def solve(block):
    rows = block.split(b'\n')
    if rows[-1] == b'':
        rows.pop()
    R = len(rows)
    C = len(rows[0])
    W = C + 2
    seen = bytearray(b'\x01') * ((R + 2) * W)
    s = e = -1
    for r, row in enumerate(rows):
        base = (r + 1) * W + 1
        seen[base:base + C] = row.translate(_table)
        i = row.find(b'S')
        if i >= 0:
            s = base + i
        i = row.find(b'E')
        if i >= 0:
            e = base + i
    seen[s] = 1
    front = [s]
    dist = 0
    while front:
        dist += 1
        nxt = []
        ap = nxt.append
        for v in front:
            u = v - 1
            if not seen[u]:
                seen[u] = 1
                ap(u)
            u = v + 1
            if not seen[u]:
                seen[u] = 1
                ap(u)
            u = v - W
            if not seen[u]:
                seen[u] = 1
                ap(u)
            u = v + W
            if not seen[u]:
                seen[u] = 1
                ap(u)
        if seen[e]:
            return dist
        front = nxt
    return -1


def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outd = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    names = [n for n in os.listdir(inp) if n.endswith('.in')]
    name = names[0]
    data = open(os.path.join(inp, name), 'rb').read()
    answers = [str(solve(b)) for b in data.split(b'\n\n')]
    with open(os.path.join(outd, name[:-3] + '.out'), 'w') as f:
        f.write('\n'.join(answers))
        f.write('\n')


main()
