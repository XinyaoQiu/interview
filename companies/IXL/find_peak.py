from collections import deque


def find_peak(nums):
    L, R = 0, len(nums) - 2
    while L <= R:
        M = (L + R) // 2
        if nums[M] > nums[M + 1]:
            R = M - 1
        else:
            L = M + 1
    return L


# follow-up 1: global peak is the maximum
def find_global_peak(nums):
    best = 0
    for i in range(1, len(nums)):
        if nums[i] > nums[best]:
            best = i
    return best


# follow-up 2: p = total number of peaks, adjacent values assumed distinct
def find_global_peak_few(nums, p):
    n = len(nums)
    if n == 1:
        return 0

    def up(i):
        return nums[i] < nums[i + 1]

    peaks = []
    if not up(0):
        peaks.append(0)
    if up(n - 2):
        peaks.append(n - 1)

    ranges = deque([(0, n - 2)])
    while ranges and len(peaks) < p:
        l, r = ranges.popleft()
        if up(l) and not up(r):
            lo, hi = l, r
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if up(mid):
                    lo = mid
                else:
                    hi = mid
            peaks.append(hi)
            ranges.appendleft((hi, r))
            ranges.appendleft((l, lo))
        elif r - l > 1:
            mid = (l + r) // 2
            ranges.append((l, mid))
            ranges.append((mid, r))

    return max(peaks, key=lambda i: nums[i])


# follow-up 3: strictly greater than both neighbors, -1 if none
def find_strict_peak(nums):
    n = len(nums)
    for i in range(n):
        left_ok = i == 0 or nums[i] > nums[i - 1]
        right_ok = i == n - 1 or nums[i] > nums[i + 1]
        if left_ok and right_ok:
            return i
    return -1
