import os

def main():
    name = os.listdir('/input')[0]
    nums = list(map(int, open('/input/' + name, 'rb').read().split()))
    n, m = nums[0], nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # Pack each edge into one int (w<<32 | u<<16 | v; n<=50000<2**16)
        # so the built-in sort compares plain ints instead of tuples.
        edges = [(nums[i + 2] << 32) | (nums[i] << 16) | nums[i + 1]
                 for i in range(2, 2 + 3 * m, 3) if nums[i] != nums[i + 1]]
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            u = (e >> 16) & 65535
            v = e & 65535
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += e >> 32
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    with open('/output/' + name[:-2] + 'out', 'w') as f:
        f.write(str(ans) + '\n')

main()
