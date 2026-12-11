import os


def solve():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as fh:
        nums = list(map(int, fh.read().split()))
    n, m = nums[0], nums[1]
    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        # Pack each edge into one int (w<<32 | u<<16 | v; n <= 50000 < 2**16)
        # so sort compares plain ints and the scan unpacks with bit ops.
        edges = [(nums[i + 2] << 32) | (nums[i] << 16) | nums[i + 1]
                 for i in range(2, 2 + 3 * m, 3) if nums[i] != nums[i + 1]]
        edges.sort()

        parent = list(range(n))
        rank = [0] * n
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            ru = (e >> 16) & 65535
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = e & 65535
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru == rv:
                continue
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += e >> 32
            taken += 1
            if taken == need:
                break
        answer = total if taken == need else -1

    with open('/output/' + name[:-2] + 'out', 'w') as fh:
        fh.write(str(answer) + '\n')


solve()
