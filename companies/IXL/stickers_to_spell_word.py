from collections import Counter

def min_stickers(stickers, target):
    n = len(target)
    memo = {}

    def dfs(mask):
        if mask == 1 << n - 1:
            return 0
        if mask in memo:
            return memo[mask]
        first = 0
        while mask >> first & 1:
            first += 1
        res = n + 1
        for sticker in stickers:
            cnt = Counter(sticker)
            if not cnt[target[first]]:
                continue
            new_mask = mask
            for i in range(first, n):
                if not (mask >> i & 1) and cnt[target[i]]:
                    cnt[target[i]] -= 1
                    new_mask |= 1 << i
            res = min(res, dfs(new_mask) + 1)
        memo[mask] = res
        return res

    ans = dfs(0)
    return ans if ans <= n else -1


# follow-up: each sticker has a cost, unlimited copies
def min_cost(stickers, costs, target):
    n = len(target)
    memo = {}

    def dfs(mask):
        if mask == 1 << n - 1:
            return 0
        if mask in memo:
            return memo[mask]
        first = 0
        while mask >> first & 1:
            first += 1
        res = float('inf')
        for sticker, cost in zip(stickers, costs):
            cnt = Counter(sticker)
            if not cnt[target[first]]:
                continue
            new_mask = mask
            for i in range(first, n):
                if not (mask >> i & 1) and cnt[target[i]]:
                    cnt[target[i]] -= 1
                    new_mask |= 1 << i
            res = min(res, dfs(new_mask) + cost)
        memo[mask] = res
        return res

    ans = dfs(0)
    return ans if ans < float('inf') else -1


print(min_stickers(["with", "example", "science"], "thehat"))
print(min_stickers(["notice", "possible"], "basicbasic"))
print(min_stickers(["a"], "aaa"))

print(min_cost(["ab", "a", "b"], [10, 3, 3], "ab"))
print(min_cost(["ab", "a", "b"], [5, 3, 3], "ab"))
print(min_cost(["a"], [2], "aaa"))
print(min_cost(["x"], [1], "a"))
