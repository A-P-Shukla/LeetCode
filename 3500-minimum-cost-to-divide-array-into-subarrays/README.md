#3500. Minimum Cost to Divide Array Into Subarrays

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Array, Dynamic Programming, Prefix Sum, Li Chao Tree |
| Date | 2026-12-18 |
| LeetCode Link | https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/ |

## Intuition & Approach

The problem requires partitioning the array `nums` into consecutive non-empty subarrays to minimize a specific cost function. The cost of the *i*-th subarray depends on:
- The *prefix sum* of `nums` up to the end index of that subarray (not just the subarray itself!)
- The *sum of costs* within that subarray
- A penalty term `k * i`, where `i` is the subarray index (1-based)

Let’s denote:
- `prefixSum[i] = nums[0] + nums[1] + ... + nums[i-1]`
- `prefixCost[i] = cost[0] + cost[1] + ... + cost[i-1]`

Then, the cost of subarray `nums[l..r]` (0-indexed, inclusive) as the *i*-th subarray is:
```
cost(l, r, i) = (prefixSum[r+1] + k * i) * (prefixCost[r+1] - prefixCost[l])
```

This is because:
- `prefixSum[r+1] = nums[0..r]`
- `prefixCost[r+1] - prefixCost[l] = cost[l..r]`

Now observe: the cost of a subarray depends on the *global position* `i` of the subarray in the partition — meaning we cannot compute edge weights independently of how many splits occurred before.

This is classic dynamic programming territory with a *segmented* cost function. Let `dp[r]` be the minimum total cost to partition `nums[0..r]` (inclusive).

Transition: To compute `dp[r]`, consider the last subarray ending at `r`, starting at some index `l` (0 ≤ `l` ≤ `r`). Suppose this is the *i*-th subarray. Then the first `l` elements (`0..l-1`) form the first `i-1` subarrays, and we need to know `i`. But `i` is simply `# of subarrays in the prefix ending at l-1` + 1 — and that’s not encoded in `dp[l-1]`, which only stores total cost.

Thus, we need to augment `dp` with additional state. However, we can reframe the recurrence more cleverly.

Let’s define:
- `dp[r]` = minimum cost to partition `nums[0..r]`, *where the last subarray is the i-th*, but *i itself is variable*.

Observation: If the last subarray starts at `l`, and the prefix `0..l-1` is partitioned into `(i−1)` subarrays with minimum cost `dp'[l−1]`, then the cost of adding subarray `[l..r]` as the *i*-th one is:

```
total = dp'[l−1] + (prefixSum[r+1] + k * i) * (prefixCost[r+1] - prefixCost[l])
```

But `dp'[l−1]` is *not* a single value — it's multi-valued (one for each possible `i−1`). So we need to track DP states indexed by number of subarrays used so far.

Let `dp[i][r]` = minimum cost to partition `nums[0..r]` into exactly `i` subarrays.

Base: `dp[1][r] = (prefixSum[r+1] + k*1) * prefixCost[r+1]`

Transition:
```
dp[i][r] = min over l in [0..r-1] of {
    dp[i-1][l] + (prefixSum[r+1] + k*i) * (prefixCost[r+1] - prefixCost[l+1])
}
```

Explanation:
- `dp[i-1][l]`: cost for first `i-1` subarrays covering `0..l`
- `prefixCost[r+1] - prefixCost[l+1]` = `cost[l+1..r]`
- `prefixSum[r+1] + k*i` = `sum(nums[0..r]) + k*i`

Now, expanding the transition term:
```
dp[i-1][l] + (S + k*i) * (C - c_l)
= dp[i-1][l] + (S + k*i)*(C) - (S + k*i)*c_l
where S = prefixSum[r+1], C = prefixCost[r+1], c_l = prefixCost[l+1]

= dp[i-1][l] - (S + k*i)*c_l + (S + k*i)*C
```

For fixed `r` and `i`, the term `(S + k*i)*C` is constant. So minimizing the expression reduces to minimizing:
```
dp[i-1][l] - (S + k*i) * c_l = dp[i-1][l] - (prefixSum[r+1] + k*i) * prefixCost[l+1]
```

Let `x = prefixCost[l+1]`, `y = dp[i-1][l]`, then the linear function in variable `m = -(prefixSum[r+1] + k*i)` is:
```
y + m * x
```
We want the minimum over all `(x, y)` points from valid `l`. This is exactly a **Convex Hull Trick (CHT)** / **Li Chao Tree** setting: evaluating minimum of linear functions at query points.

Specifically, as `i` and `r` increase, we add lines of the form `f_l(m) = -x * m + y`, and query at `m = prefixSum[r+1] + k*i`.

But note: `x = prefixCost[l+1]` increases with `l`, and `m = prefixSum[r+1] + k*i` increases with `r` and `i`.

However, `i` only goes up to `n` (max `1000`), and `n ≤ 1000`, so an **O(n²)** DP is feasible:
```
dp[i][r] = min over l < r of { dp[i-1][l] + (prefixSum[r+1] + k*i) * (prefixCost[r+1] - prefixCost[l+1]) }
```
Nested loops: `i` up to `n`, `r` up to `n`, `l` up to `r` → O(n³) = 1e9 worst-case — too slow.

We optimize by fixing `i`, and for each `r`, iterate `l` — still O(n²) per `i`, total O(n³).

But note constraints: `n ≤ 1000`, so O(n²) is acceptable (1e6 operations), but O(n³) is 1e9, borderline in C++ but not desirable.

Instead, observe that for fixed `i`, we can precompute prefix sums and use **Convex Hull Trick** to reduce inner minimization to O(1) or O(log n).

Lines: `f_l(m) = -prefixCost[l+1] * m + dp[i-1][l] + prefixCost[l+1] * (prefixSum[r+1] + k*i)` — wait, that still depends on `r`. Not independent.

Alternative approach: Since `n` is only up to 1000, O(n²) DP is viable.

Define:
- `dp[r]` = min cost to partition `nums[0..r]`, **without** tracking number of subarrays.
But as we saw, that’s insufficient.

We use `dp[r] = min over l of { dp[l-1] + (prefixSum[r+1] + k * cnt(l,r)) * (prefixCost[r+1] - prefixCost[l]) }`, but `cnt` is unknown.

Instead, compute for all possible numbers of subarrays, then take `min over i`. That’s O(n²) space/time.

But a better insight: Let’s define `dp[r]` = min cost to partition `0..r`, *and* maintain the *number of subarrays used*. That’s still multi-dimensional.

Given `n ≤ 1000`, the most straightforward and sufficient solution is **O(n²) DP with double loop**.

Let’s define:
- `dp[i]` = minimum cost to partition `nums[0..i-1]` (i.e., first `i` elements), with the last subarray being the *j*-th, but `j` is implicit.

Instead, let’s do:
- `dp[i]` = minimum total cost for `nums[0..i-1]`
- To compute `dp[i]`, iterate over all possible last segment start `j`, where `0 ≤ j < i`. Then:
  - The last segment is `nums[j..i-1]`
  - How many subarrays are in `0..j-1`? Unknown.

Wait — here’s the key: The term `k * i` depends on the *global order* of the subarray. So we need to know how many subarrays came before.

Thus, two options:
1. State: `dp[i][c]` = min cost to partition first `i` elements into `c` subarrays. Then answer is `min_c dp[n][c]`.
2. State: `dp[i]` but iterate over all ways to pick the last segment and assume the count is `c`, and add a term depending on `c`.

Option 1 is clean. Dimensions: `i ∈ [0,n]`, `c ∈ [1,n]` → O(n²) states. Transitions: O(n) per state (try split point), total O(n³) = 1e9 for n=1000 — too slow.

But note: `n ≤ 1000`, and worst-case O(n³) = 1e9, which is about 1 second in optimized C++, but we can do better.

Let’s refine transition:
```
dp[c][i] = min_{j < i} { dp[c-1][j] + (prefixSum[i] + k * c) * (prefixCost[i] - prefixCost[j]) }
```
where `prefixSum[i] = sum(nums[0..i-1])`, `prefixCost[i] = sum(cost[0..i-1])`.

Now, for fixed `c`, as `i` increases, we want:
```
min_j { dp[c-1][j] + (S_i + k*c) * (C_i - C_j) }
= min_j { dp[c-1][j] - (S_i + k*c) * C_j } + (S_i + k*c) * C_i
```
Define:
- `m = S_i + k*c`
- `x_j = C_j`
- `y_j = dp[c-1][j]`

Then the expression becomes: `min_j { y_j - m * x_j } + m * C_i`.

So for fixed `c`, as `i` increases (so `m` increases), and `x_j = C_j` increases with `j`, we can use **Convex Hull Trick (CHT)** with lines added in increasing `x_j` slope? Wait — lines are `f_j(m) = -x_j * m + y_j`, and we query at `m`.

Here, the *slope* is `-x_j = -C_j`, which is decreasing (more negative) as `j` increases since `C_j` increases.

The query points `m = S_i + k*c` increase with `i` (since `S_i` increases), so we can use **monotonic queue CHT**.

Specifically, since:
- Slopes `-x_j` are decreasing (monotonic)
- Query points `m` are increasing (monotonic)

We can use a deque to maintain the hull and query in O(1) amortized.

Thus, for each `c` from 1 to `n`:
- Initialize empty deque
- Insert line `j=0`: line corresponding to `dp[c-1][0]`, but `dp[c-1][0]` only exists if `c-1 == 0` and `j=0` implies empty prefix, which isn’t allowed for subarrays (non-empty). So base cases:
  - `dp[0][0] = 0` (0 elements, 0 subarrays)
  - For `c ≥ 1`, `dp[c][i]` defined for `i ≥ c` (minimum one element per subarray)

So for `c=1`:
- `dp[1][i] = (S_i + k*1) * C_i` for `i ≥ 1`

For `c ≥ 2`, we compute using hull.

Algorithm per `c`:
1. Initialize deque
2. For `j = c-1` to `n-1` (since we need `j >= c-1` for `c-1` subarrays covering `j` elements):
   - Add line for `j` (from `dp[c-1][j]`) to deque (with slope `-C_j`, intercept `dp[c-1][j]`)
   - For all `i > j` where we might use it: instead, iterate `i` and add `j` as we go.

Better: For fixed `c`, iterate `i` from `c` to `n`:
- Add line for `j = i-1` (if `i-1 >= c-1`) — but lines are for fixed `j`, used for future `i`, so:
  - When computing `dp[c][i]`, lines up to `j = i-1` should be in hull.
  - So loop `i` from `c` to `n`:
     - For `j = i-1`, if `j >= c-1`, add line `j` to hull
     - Query at `m = S_i + k*c`

But note: lines are added in increasing `j`, so `C_j` increases ⇒ slope `-C_j` decreases ⇒ slopes decreasing.

And `m = S_i + k*c` increases with `i`.

Thus, monotonic CHT applies.

Steps for each `c` (2 to n):
- deque `dq`
- For `i` from `c` to `n`:
   - If `i - 1 >= c - 1` (i.e., `i >= c`, so `i-1 >= c-1` holds), then:
      - Let `j = i-1`
      - Add line with slope `m_j = -prefixCost[j]`, intercept `b_j = dp[c-1][j]`
      - While hull has ≥2 lines and new line and last line intersect before previous intersection, pop back
   - Query at `x = prefixSum[i] + k*c`:
      - While hull has ≥2 lines and value of first line at x ≥ second, pop front
      - Use first line to compute `val = m*x + b`
   - `dp[c][i] = val + (prefixSum[i] + k*c) * prefixCost[i]`

Space O(n) since we only need previous row `c-1`.

Wait, but lines must be added before query — yes, for `dp[c][i]`, lines for `j < i` (i.e., `j <= i-1`) are added.

So loop `i` from `c` to `n`:
- Before query, add line for `j = i-1` (if `i-1 >= c-1`, which is true since `i >= c` ⇒ `i-1 >= c-1`)
- Then query for `i`

Yes.

Thus, total time: O(n²), space O(n).

Now implement:

Base: `dp0[i] = (S_i + k) * C_i` for `c=1`, where `S_i = prefixSum[i]`, `C_i = prefixCost[i]`.

Then for `c=2..n`:
- `dp_c[i] = min_{j < i} dp_{c-1}[j] + (S_i + k*c)*(C_i - C_j)`

Using CHT optimization.

But note: constraints say `n ≤ 1000`, so even O(n²) without CHT (1e6 operations) is acceptable — simpler to implement.

Let’s verify: For `n=1000`, number of `(c,i)` pairs: ~500k, and for each, inner loop over `j` gives 500k * 1000 = 5e8 worst-case — borderline in C++ (maybe 1-2 seconds), but Python would be slow.

However, LeetCode accepts O(n²) DP in C++ for n=1000.

Let’s do O(n²) DP first — simpler and robust.

Define:
- `dp[i]` = minimum cost to partition first `i` elements (i.e., `nums[0..i-1]`) into any number of subarrays.
But again, missing count.

So define `dp[i]` with extra state: `dp[i][c]` is too heavy.

Alternative: Since the penalty `k*i` depends on the count, and count is at most `n`, and `n=1000`, O(n²) DP over `(i,c)` with O(n) transition per state is O(n³)=1e9 — too slow.

But we can optimize the inner loop: for fixed `c`, the transition is separable and can be done in O(1) per `i` using precomputation:

`dp[c][i] = min_j { dp[c-1][j] + (S_i + k*c)*(C_i - C_j) }`
= `min_j { dp[c-1][j] - (S_i + k*c)*C_j } + (S_i + k*c)*C_i`

Let `A = S_i + k*c` (known for fixed `i,c`).
Then we need `min_j { dp[c-1][j] - A * C_j }`.

This is a dot product minimization: given points `(C_j, dp[c-1][j])`, minimize `(1)*dp[c-1][j] + (-A)*C_j`.

No obvious precomputation, but since `C_j` are integers in [0, 1e6] (max sum = 1e6), but `j` only has `n` values, we cannot avoid O(j) per query unless using CHT.

Given `n=1000`, doing a loop over `j` for each `(c,i)` is O(n³) = ~3.3e8 in worst-case (n=1000: sum_{c=1}^{1000} (1000-c+1)*(c-1) ≈ n³/6 = 1.6e8), which in C++ is acceptable.

Let’s compute worst-case operations:
- For `c` from 1 to `n`:
   - For `i` from `c` to `n`:
      - For `j` from `c-1` to `i-1`:
- Number of iterations = sum_{c=1}^n sum_{i=c}^n (i - c + 1) = sum_{c=1}^n sum_{l=1}^{n-c+1} l = sum_{c=1}^n (n-c+1)(n-c+2)/2 = sum_{m=1}^n m(m+1)/2 = O(n³)/6 ≈ 166e6 for n=1000.

Yes, 166 million iterations in C++ is ~0.5–1.5 seconds — acceptable.

In Python, 166e6 iterations is too slow (minutes), but LeetCode Python time limit is higher for this kind of problem? Actually, LeetCode often sets tight limits, so for Python we should use the convex hull trick.

But the problem says `n ≤ 1000`, and in C++, O(n³) is ok.

We’ll implement O(n²) DP per number of subarrays, with the inner loop optimized.

Actually, let’s compute exact count: `n=1000`, sum_{c=1}^{1000} sum_{i=c}^{1000} (i - c + 1) = sum_{c=1}^{1000} T_{n-c+1} where T_m = m(m+1)/2.

= sum_{m=1}^{1000} m(m+1)/2 = (1/2)(sum m² + sum m) = (1/2)(n(n+1)(2n+1)/6 + n(n+1)/2) = (1/2)(1000*1001*2001/6 + 1000*1001/2)
≈ (1/2)(333,833,500 + 500,500) = ~167,167,000.

167 million iterations — in C++ with simple operations per iteration (a few adds, multiplies), it’s ~0.5 seconds.

So we’ll do O(n³) DP in C++.

Steps:
1. Precompute prefix sums of `nums` and `cost`:
   - `S[i] = nums[0] + ... + nums[i-1]` for `i=0..n`, `S[0]=0`
   - `C[i] = cost[0] + ... + cost[i-1]` for `i=0..n`, `C[0]=0`
2. Initialize `dp[c][i]` for `i < c` as infinity (impossible)
3. Base case `c=1`: `dp[1][i] = (S[i] + k) * C[i]` for `i=1..n`
4. For `c=2` to `n`:
   - For `i=c` to `n`:
      - `dp[c][i] = min_{j=c-1}^{i-1} ( dp[c-1][j] + (S[i] + k*c) * (C[i] - C[j]) )`
5. Answer = min over `c=1..n` of `dp[c][n]`

Note: `dp[c][i]` only depends on previous `c-1`, so we can use 1D DP and iterate backward for `c`.

Actually, to save space, use two arrays: `prev[i] = dp[c-1][i]`, `curr[i] = dp[c][i]`.

Initialize `prev[i] = (S[i] + k) * C[i]` for `i>=1`, `prev[0]=inf`.

Then for `c=2..n`:
   - For `i=c` to `n`:
      - `curr[i] = inf`
      - For `j=c-1` to `i-1`:
         - `cost_seg = (S[i] + k*c) * (C[i] - C[j])`
         - `total = prev[j] + cost_seg`
         - `curr[i] = min(curr[i], total)`
   - `prev = curr`

After loop, `answer = min(prev[n], dp_prev[n]... but prev is for last c)

Actually, we need to keep track of all `c`, so at each `c`, update global answer.

But simpler: after computing `prev` for all `i` for a given `c`, if `prev[n]` is computed, update answer.

Wait — `prev[n]` is the cost for partitioning all `n` elements into exactly `c` subarrays. So we can do:

Initialize `ans = inf`
Compute `prev[i]` for `c=1`, then `ans = min(ans, prev[n])`
For `c=2..n`:
   - compute `curr[i]` for `i=c..n`
   - `ans = min(ans, curr[n])`

But `prev[n]` for `c=1` is defined only if `n>=1`. So:

- `dp[1][n]` is valid.
- For `c>n`, impossible (since at least one element per subarray), so loop `c=1..n`.

Yes.

Now implement.

Edge: `n=1` — one element.

Let’s test with example 1:
- `nums = [3,1,4], cost = [4,6,6], k=1`
- `S = [0,3,4,8]`
- `C = [0,4,10,16]`

`c=1`:
- `i=1`: `(S[1]+1)*C[1] = (3+1)*4 = 16`
- `i=2`: `(4+1)*10 = 50`
- `i=3`: `(8+1)*16 = 144`

`c=2`:
- `i=2`: `j=1`: `prev[1] + (S[2]+2)*(C[2]-C[1]) = 16 + (4+2)*(10-4) = 16 + 6*6 = 52`
- `i=3`: `j=1`: `16 + (8+2)*(16-4) = 16 + 10*12 = 136`; `j=2`: `50 + (8+2)*(16-10) = 50 + 10*6 = 110`
- So `dp[2][3] = 110`

`c=3`:
- `i=3`: `j=2`: `dp[2][2] + (S[3]+3)*(C[3]-C[2]) = 52 + (8+3)*(16-10) = 52 + 11*6 = 118`
- Or `j=1`: but `c=3` requires `j>=2`, so only `j=2`

`c=3` gives 118, `c=2` gives 110, `c=1` gives 144 → answer = 110. Correct.

So the DP works.

Complexity: O(n³) time, O(n) space.

Now code accordingly.

## Complexity Analysis
- **Time Complexity:** $O(n^3)$ where $n = \text{len(nums)}$. There are $O(n)$ possible numbers of subarrays, and for each, $O(n^2)$ operations to fill the DP table via nested loops over split points.
- **Space Complexity:** $O(n)$ using two 1D arrays for DP states.