# 1688. Count of Matches in Tournament

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Math, Simulation |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/count-of-matches-in-tournament/](https://leetcode.com/problems/count-of-matches-in-tournament/) |

## Intuition

The simulation approach works — repeatedly halve the number of teams (rounding down, plus one bye if odd) until one team remains — but it obscures a simple invariant.

**Key insight:** Every match has exactly **one loser**, and every loser is **eliminated immediately and permanently**. To reduce `n` teams down to a single winner, exactly `n - 1` teams must be eliminated. Since each match eliminates exactly one team, exactly `n - 1` matches are played — regardless of the bracket structure or whether rounds have odd/even numbers of teams.

**Why the odd/even branching doesn't matter:** Whether a round has a bye or not, each match still eliminates exactly one team. The total elimination count is always `n - 1`.

**Simulation alternative:** Round by round — `floor(n/2)` matches per round, `ceil(n/2)` teams advance. This correctly accumulates to `n - 1` as well, but requires $O(\log n)$ iterations instead of $O(1)$.

## Complexity Analysis

- **Time Complexity:** $O(1)$ — direct formula.
- **Space Complexity:** $O(1)$.
