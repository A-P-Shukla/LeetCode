# 319. Bulb Switcher
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Math, Brainteaser |
| Date | 2026-12-24 |
| LeetCode Link | https://leetcode.com/problems/bulb-switcher/ |

## Intuition & Approach
1. **Toggle pattern insight** – A bulb is toggled once for every divisor of its index `k`.  
   - Round `i` toggles every `i`‑th bulb, therefore bulb `k` receives a toggle for each `i` that divides `k`.  
2. **Parity of divisor count** – A bulb ends **on** iff it is toggled an odd number of times.  
   - Divisors normally come in pairs `(d, k/d)`.  
   - Only when `k` is a perfect square does one divisor pair collapse into a single value (`d = sqrt(k)`), leading to an odd count.  
3. **Result** – The number of bulbs that stay on after `n` rounds equals the count of perfect squares ≤ `n`.  
   - This is exactly `⌊√n⌋`.  

### Why a naïve simulation fails
- Simulating each round costs `O(n log n)` time and `O(n)` memory, impossible for `n = 10⁹`.  
- The mathematical reduction to square roots collapses the problem to constant‑time arithmetic.

### Chosen algorithm
- Compute the integer part of the square root of `n`.  
- In C++: `static_cast<int>(std::sqrt(static_cast<double>(n)))`.  
- In Python: `math.isqrt(n)` – exact integer square root without floating‑point error.

Both languages provide O(1) time and O(1) extra space.

## Complexity Analysis
- **Time Complexity:** `O(1)` – a single arithmetic operation.  
- **Space Complexity:** `O(1)` – only a few primitive variables.